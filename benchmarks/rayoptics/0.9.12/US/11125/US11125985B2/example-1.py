"""US11125985B2/example-1: zoom lens, 28 elements, 29.075 to 100.309 mm, f/2.75 to 2.76. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d17, d25, d28, d34
    1: (29.075, 2.75, 39.6, 1.411, 1.459, 44.953, 21.629),
    2: (100.309, 2.76, None, 65.032, 1.43, 1.442, 1.548),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 3.8882182e-07, -9.1897088e-11, 7.9215941e-14, -8.9065753e-17, 8.6174771e-20, -5.3813067e-23, 1.9581146e-26, -3.8281388e-30, 3.1325341e-34),
    16: (0.0, -7.4773869e-07, 4.5963301e-11, -1.2202598e-12, 2.9094958e-15, -4.5347348e-18, 4.3917309e-21, -2.6001121e-24, 8.5959666e-28, -1.215853e-31),
    18: (0.0, 2.1781857e-07, 5.8392965e-10, -1.0654439e-12, 1.5289095e-16, 3.3523411e-18, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d17, d25, d28, d34):
    """Surfaces 1 to 50: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (182.95915, 2.9, (1.7725, 49.6)),  # 1
        (49.51163, 26.465, None),
        (-91.62241, 2.399, (1.55032, 75.5)),
        (1344.71083, 0.914, None),
        (94.04762, 4.917, (1.53996, 59.46)),  # 5
        (158.6549, 3.275, None),
        (140.46549, 13.012, (1.437, 95.1)),
        (-138.8907, 0.126, None),
        (159.36792, 2.399, (1.84666, 23.78)),
        (101.97521, 14.569, None),  # 10
        (62.95592, 13.112, (1.437, 95.1)),
        (1369.37943, 0.5, None),
        (461.49776, 2.42, (1.51823, 58.9)),
        (124.20174, 10.143, (1.437, 95.1)),
        (-191.30086, 0.121, None),  # 15
        (79.34633, 5.001, (1.57135, 52.95)),
        (235.37997, d17, None),
        (115.85199, 1.0, (1.90366, 31.31)),
        (29.40782, 6.645, None),
        (-102.25402, 1.01, (1.497, 81.54)),  # 20
        (32.873, 6.044, (2.00069, 25.46)),
        (37408.0679, 3.791, None),
        (-46.11695, 1.53, (1.80518, 25.46)),
        (-40.53811, 0.71, (1.8042, 46.5)),
        (282.34052, d25, None),  # 25
        (441.55493, 4.011, (1.437, 95.1)),
        (-50.68378, 1.0, (1.85896, 22.73)),
        (-59.20285, d28, None),
        (0.0, 1.5, None),  # 29: stop
        (180.42526, 3.011, (1.883, 40.76)),  # 30
        (-179.8639, 0.123, None),
        (48.47416, 9.557, (1.48749, 70.24)),
        (-54.22144, 0.7, (1.8485, 43.79)),
        (155.61563, d34, None),
        (52.70086, 7.66, (1.53775, 74.7)),  # 35
        (-93.42345, 0.5, None),
        (376.49838, 1.2, (1.8485, 43.79)),
        (37.54054, 8.01, (1.84666, 23.83)),
        (-203.54192, 0.202, None),
        (44.31737, 8.236, (1.53775, 74.7)),  # 40
        (-48.22318, 1.1, (1.80809, 22.76)),
        (27.1863, 2.072, None),
        (40.91349, 11.882, (1.437, 95.1)),
        (-22.88129, 1.01, (1.65412, 39.68)),
        (421.77034, 4.546, None),  # 45
        (-123.74098, 1.01, (1.717, 47.93)),
        (93.94119, 5.347, (1.80518, 25.46)),
        (-106.24164, 1.0, None),
        (0.0, 2.62, (1.5168, 64.2)),
        (0.0, 36.395, None),  # 50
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
