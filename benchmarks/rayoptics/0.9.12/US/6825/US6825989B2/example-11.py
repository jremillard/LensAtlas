"""Zoom lens, 16 elements, 7.338 to 74.688 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.37  # no value depends on it

POSITIONS = {  # d6, d14, d17, d22, d25, d30
    1: (1.36006, 54.2637, 17.41698, 1.5, 6.8564, 4.4602),
    2: (12.6403, 25.04693, 12.1421, 4.1498, 7.47895, 7.59229),
    3: (31.07482, 11.10499, 8.86214, 6.85803, 6.17972, 8.3831),
    4: (48.17964, 5.19824, 6.81538, 9.34039, 5.74352, 9.82468),
    5: (61.33273, 1.70314, 1.02608, 16.90092, 6.81559, 5.356),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -8.955e-09, 8.4748e-09, 1.6761e-11),
    18: (0.0, -1.7592e-05, 4.4455e-09, -1.3451e-10),
    27: (0.0, -1.4716e-06, 1.5442e-09, -2.3629e-10),
}  # fmt: skip


def rows(d6, d14, d17, d22, d25, d30):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (89.8312, 2.6, 1.84666),  # 1
        (63.9685, 0.0006, None),
        (64.1053, 9.1675, 1.497),
        (479.8472, 0.2, None),
        (75.2405, 6.4325, 1.60311),  # 5
        (342.9922, d6, None),
        (959.9708, 1.8, 1.816),
        (18.8418, 5.38, None),
        (-472.5238, 1.1, 1.734),
        (28.939, 5.9081, None),  # 10
        (-29.2098, 1.2, 1.713),
        (100.546, 0.15, None),
        (49.3222, 7.5695, 1.6398),
        (-24.681, d14, None),
        (1133.4292, 1.2, 1.78472),  # 15
        (106.5968, 0.25, None),
        (0.0, d17, None),
        (20.1552, 5.1, 1.497),
        (-94.7419, 0.1774, None),
        (36.0051, 1.141, 1.8044),  # 20
        (13.5064, 5.5328, 1.60311),
        (-1129.4923, d22, None),
        (-72.5596, 0.9, 1.51633),
        (11.8049, 2.9338, 1.84666),
        (16.8009, d25, None),  # 25
        (91.9126, 2.9663, 1.497),
        (-29.0231, 0.15, None),
        (48.8627, 5.1022, 1.60311),
        (-13.3197, 0.85, 1.84666),
        (-48.0006, d30, None),  # 30
        (0.0, 16.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.75, 1.51633),  # 35
        (0.0, 1.24, None),  # 36
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
