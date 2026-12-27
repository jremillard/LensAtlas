"""US9823452B2/example-1: zoom lens, 9 elements, 14.22 to 40.98 mm, f/3.5 to 5.71. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d8, d14, d18
    1: (14.22, 3.5, 40.995, 6.98, 9.12, 12.54, 1.0),
    2: (23.81, 4.6, None, 9.0, 3.17, 9.53, 12.27),
    3: (40.98, 5.71, None, 4.85, 1.0, 5.31, 30.7),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -9.88881e-06, 5.72619e-08, 1.12416e-09),
    4: (0.0, -4.0123e-05, 0.0, 0.0),
    9: (0.0, -6.44677e-05, 1.38804e-07, 0.0),
    10: (0.225, 5.60522e-05, 9.01e-08, 0.0),
    17: (0.0, -2.08357e-05, 0.0, 0.0),
    18: (0.0, -5.30001e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d8, d14, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.1, 1.8, (1.83481, 42.71)),  # 1
        (11.956, 4.92, None),
        (59.823, 1.5, (1.59201, 67.02)),
        (28.155, 1.02, None),
        (19.626, 2.3, (1.92286, 20.88)),  # 5
        (32.237, d6, None),
        (-17.018, 1.2, (1.7725, 49.6)),
        (-39.471, d8, None),
        (13.205, 2.8, (1.72903, 54.04)),
        (-31.856, 1.3, None),  # 10
        (0.0, 3.06, None),  # 11: stop
        (370.897, 1.0, (1.90366, 31.32)),
        (8.966, 3.28, (1.497, 81.54)),
        (-18.854, d14, None),
        (-301.296, 3.1, (1.84666, 23.78)),  # 15
        (-26.181, 2.21, None),
        (-14.296, 1.5, (1.53071, 55.69)),
        (67.009, d18, None),
        (0.0, 2.5, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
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
