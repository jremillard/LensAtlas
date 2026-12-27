"""US9823452B2/example-10: zoom lens, 9 elements, 14.26 to 41.16 mm, f/3.6 to 5.8. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d6, d12, d17
    1: (14.26, 3.6, 40.275, 7.98, 10.58, 5.9, 1.29),
    2: (24.25, 4.5, None, 6.49, 4.67, 3.48, 10.96),
    3: (41.16, 5.8, None, 5.45, 1.0, 1.5, 26.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -3.52816e-05, -6.34338e-08, -2.46277e-09, 1.72457e-11, -1.08367e-13),
    7: (0.0, -5.8101e-05, 3.19578e-08, 0.0, 0.0, 0.0),
    8: (0.225, 6.40243e-05, -3.56726e-08, 0.0, 0.0, 0.0),
    16: (0.0, 5.29931e-05, 6.88364e-07, -2.67817e-08, 3.71008e-10, 0.0),
    17: (0.0, 4.58918e-06, -1.1176e-08, -1.2447e-08, 1.24055e-10, 0.0),
}  # fmt: skip


def rows(d4, d6, d12, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.813, 1.8, (1.80139, 45.45)),  # 1
        (13.169, 4.6, None),
        (19.214, 2.8, (1.84666, 23.78)),
        (48.038, d4, None),
        (-17.786, 1.2, (1.91082, 35.25)),  # 5
        (-40.182, d6, None),
        (13.148, 2.8, (1.76802, 49.24)),
        (-34.628, 1.3, None),
        (0.0, 3.93, None),  # 9: stop
        (411.39, 1.0, (2.00069, 25.46)),  # 10
        (8.896, 3.76, (1.497, 81.54)),
        (-14.095, d12, None),
        (-39.406, 1.5, (1.68893, 31.16)),
        (44.612, 3.0, (1.95906, 17.47)),
        (-37.129, 3.76, None),  # 15
        (-11.595, 1.5, (1.59282, 68.63)),
        (-47.504, d17, None),
        (0.0, 2.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
