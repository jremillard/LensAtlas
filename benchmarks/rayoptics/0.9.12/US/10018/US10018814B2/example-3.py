"""US10018814B2/example-3: zoom lens, 21 elements, 24.7 to 82.45 mm, f/2.88 to 4.17. RayOptics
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
    1: (24.7, 2.88, 41.2, 1.5, 23.612, 9.104, 2.0, 1.602),
    2: (49.5, 3.69, None, 13.708, 6.595, 7.953, 8.603, 11.192),
    3: (82.45, 4.17, None, 30.328, 1.5, 9.104, 8.304, 21.108),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 3.98249e-06, -1.35472e-08, 2.33425e-11, -4.97934e-14, 6.8033e-17),
    14: (0.0, -6.91076e-06, -9.38363e-09, -3.61645e-11, 0.0, 0.0),
    15: (0.0, -8.54887e-06, -1.66295e-09, -2.556e-12, 0.0, 0.0),
    31: (0.0, 9.30632e-07, -1.25999e-08, 6.47905e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d25, d28, d35):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (401.00863, 2.0, (1.92286, 20.9)),  # 1
        (121.16792, 5.742, (1.59319, 67.9)),
        (-500.0, 0.1, None),
        (52.80844, 5.796, (1.755, 52.3)),
        (147.40686, d5, None),  # 5
        (108.54719, 0.1, (1.56093, 36.6)),
        (99.55361, 1.25, (1.83481, 42.7)),
        (15.35689, 9.477, None),
        (-34.05998, 1.0, (1.804, 46.6)),
        (2673.6598, 0.729, None),  # 10
        (251.58062, 5.749, (1.80809, 22.7)),
        (-24.57937, 0.829, None),
        (-21.23925, 1.2, (1.88202, 37.2)),
        (-41.22866, d14, None),
        (86.90278, 2.077, (1.72903, 54)),  # 15
        (-447.48345, 1.0, None),
        (0.0, 1.0, None),  # 17: stop
        (33.03101, 1.012, (1.71999, 50.3)),
        (19.9901, 5.93, (1.49782, 82.6)),
        (-183.2219, 0.1, None),  # 20
        (37.75493, 4.2, (1.48749, 70.3)),
        (-92.50584, 0.1, None),
        (79.05844, 4.581, (1.95, 29.4)),
        (-30.34409, 1.0, (1.79504, 28.7)),
        (19.34777, d25, None),  # 25
        (42.98351, 5.284, (1.58313, 59.4)),
        (-22.08681, 1.0, (1.79504, 28.7)),
        (-42.74259, d28, None),
        (-142.46452, 3.388, (1.84666, 23.8)),
        (-24.56214, 1.0, (1.76801, 49.2)),  # 30
        (34.56633, 4.383, None),
        (34.09549, 10.068, (1.49782, 82.6)),
        (-22.62444, 2.036, None),
        (-21.66642, 1.35, (1.90366, 31.3)),
        (-72.61079, d35, None),  # 35
        (211.4, 2.805, (1.755, 52.3)),
        (0.0, 18.993, None),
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
