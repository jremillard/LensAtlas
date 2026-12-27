"""US10018814B2/example-6: zoom lens, 21 elements, 24.7 to 82.46 mm, f/2.88 to 4.12. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d14, d25, d28, d35
    1: (24.7, 2.88, 41.2, 1.5, 23.482, 8.944, 2.0, 4.687),
    2: (49.5, 3.58, None, 15.191, 6.907, 7.575, 8.848, 12.268),
    3: (82.46, 4.12, None, 30.588, 1.5, 8.944, 8.851, 22.315),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.15342e-05, -2.68541e-08, 6.60621e-11, -1.47648e-13, 2.0096e-16),
    14: (0.0, -3.91709e-06, -7.48599e-09, -2.8271e-11, 0.0, 0.0),
    15: (0.0, -9.35866e-06, -2.05242e-09, -7.75454e-12, 0.0, 0.0),
    31: (0.0, 1.33757e-06, -1.37803e-08, 7.72183e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d28, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (392.75985, 2.0, (1.92286, 20.9)),  # 1
        (119.59613, 5.794, (1.59319, 67.9)),
        (-500.0, 0.1, None),
        (51.57912, 5.854, (1.755, 52.3)),
        (137.7473, d5, None),  # 5
        (161.69102, 0.1, (1.56093, 36.6)),
        (96.90163, 1.25, (1.83481, 42.7)),
        (15.23869, 9.338, None),
        (-29.78956, 1.0, (1.804, 46.6)),
        (-188.44242, 0.1, None),  # 10
        (95.54244, 5.972, (1.80809, 22.7)),
        (-25.31883, 0.699, None),
        (-21.69584, 1.2, (1.88202, 37.2)),
        (-54.4573, d14, None),
        (115.10942, 2.078, (1.72903, 54)),  # 15
        (-187.67701, 1.0, None),
        (0.0, 1.0, None),  # 17: stop
        (34.13749, 1.0, (1.71999, 50.3)),
        (21.51053, 5.519, (1.49782, 82.6)),
        (-269.16753, 0.1, None),  # 20
        (46.87275, 4.114, (1.48749, 70.3)),
        (-68.8674, 0.1, None),
        (101.74251, 4.5, (1.95, 29.4)),
        (-30.45826, 1.0, (1.79504, 28.7)),
        (21.82068, d25, None),  # 25
        (42.76309, 5.976, (1.58313, 59.4)),
        (-18.88564, 1.0, (1.79504, 28.7)),
        (-35.66684, d28, None),
        (-173.43687, 3.567, (1.84666, 23.8)),
        (-23.1072, 1.0, (1.76801, 49.2)),  # 30
        (32.70838, 3.851, None),
        (31.149, 9.731, (1.49782, 82.6)),
        (-21.98428, 1.876, None),
        (-20.6851, 1.35, (1.90366, 31.3)),
        (-63.60008, d35, None),  # 35
        (-198.28686, 2.001, (1.755, 52.3)),
        (-270.03296, 18.314, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
