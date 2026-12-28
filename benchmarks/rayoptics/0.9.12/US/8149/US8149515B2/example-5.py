"""US8149515B2/example-5: zoom lens, 12 elements, 7 to 53.74 mm, f/3.11 to 4.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d21, d24
    1: (7.0, 3.11, 29.0, 0.6, 11.42, 13.03, 13.55, 7.66),
    2: (20.15, 3.71, 10.9, 7.26, 4.73, 5.45, 19.47, 9.28),
    3: (53.74, 4.44, 4.13, 11.71, 0.3, 2.8, 28.93, 2.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.867091, -2.07518e-05, 1.42567e-07, -2.529e-08, 3.48108e-10),
    16: (-0.448898, -7.59908e-05, -2.63291e-07, -8.45311e-09, 0.0),
    20: (0.422377, 3.44407e-06, 2.43684e-07, 5.78953e-08, 0.0),
    22: (0.122038, -1.60158e-06, 2.33052e-06, -9.37529e-08, 1.44928e-09),
}  # fmt: skip


def rows(d5, d11, d13, d21, d24):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.94, 1.2, (1.84666, 23.8)),  # 1
        (23.137, 5.05, (1.5924, 68.3)),
        (-259.356, 0.05, None),
        (21.007, 4.05, (1.7725, 49.6)),
        (87.358, d5, None),  # 5
        (71.299, 0.7, (1.883, 40.8)),
        (8.213, 3.67, None),
        (-14.347, 0.7, (1.883, 40.8)),
        (23.448, 0.05, None),
        (16.39, 1.95, (2.14352, 17.8)),  # 10
        (723.372, d11, None),
        (0.0, 8.5, (1.834, 37.2)),
        (0.0, d13, None),
        (100.0, 1.0, (1.834, 37.2)),
        (39.837, 2.93, None),  # 15
        (8.475, 2.8, (1.651, 56.2)),  # 16: stop
        (-199.396, 1.04, None),
        (24.325, 0.7, (1.8061, 33.3)),
        (8.059, 0.62, None),
        (23.985, 1.98, (1.497, 81.6)),  # 20
        (-24.828, d21, None),
        (13.596, 2.67, (1.51633, 64.1)),
        (-38.595, 0.6, (1.84666, 23.8)),
        (1059.708, d24, None),
        (0.0, 0.31, (1.54427, 70.6)),  # 25
        (0.0, 0.5, (1.494, 75)),
        (0.0, 0.4, None),
        (0.0, 0.5, (1.49831, 65.1)),
        (0.0, 0.22, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
