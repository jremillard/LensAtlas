"""Miniature camera lens, 7 elements, 4.26 mm, f/1.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.781, 0.03125, -0.010809, 0.023401, -0.037078, 0.031038, -0.015056, 0.0036833, -0.00033808, 0.0),
    2: (-23.485, 0.047819, -0.016514, -0.023399, -0.0035107, 0.017796, -0.0071713, 0.00042622, 0.00015936, 0.0),
    3: (-6.0037, -0.06517, 0.11197, -0.17783, 0.15133, -0.080397, 0.032299, -0.0089499, 0.0011403, 0.0),
    4: (-3.8976, -0.076752, 0.14527, -0.22411, 0.23451, -0.1559, 0.06622, -0.014625, 0.00084677, 0.0),
    5: (0.4436, -0.057412, 0.04149, -0.047878, 0.0093743, 0.04739, -0.067056, 0.040822, -0.0094912, 0.0),
    6: (5.0, -0.017824, -0.00040785, -0.042148, 0.099187, -0.14911, 0.12541, -0.052521, 0.0083649, 0.0),
    8: (-99.0, -0.10762, 0.174, -0.85716, 2.3415, -4.0457, 4.4196, -2.9252, 1.0733, -0.16864),
    9: (5.0, -0.1129, 0.14079, -0.38336, 0.58452, -0.58695, 0.40211, -0.163, 0.03231, -0.0020883),
    10: (5.0, -0.088023, 0.096116, 0.020643, -0.33076, 0.49289, -0.40265, 0.21337, -0.06804, 0.0095079),
    11: (5.0, -0.10789, -0.1101, 0.483, -0.64967, 0.43321, -0.14487, 0.017796, 0.0017263, -0.00046758),
    12: (-4.3438, 0.026126, -0.38692, 0.4958, -0.35439, 0.13255, -0.01806, -0.0031982, 0.0013537, -0.00012747),
    13: (-99.0, 0.21798, -0.46746, 0.45109, -0.28074, 0.11446, -0.029949, 0.0048076, -0.00042763, 1.6012e-05),
    14: (5.0, -0.22087, 0.088758, -0.014959, 0.00096019, -1.9872e-07, 6.9251e-06, -1.6053e-06, 6.199e-08, 1.2297e-09),
    15: (-10.6627, -0.12872, 0.068184, -0.025193, 0.0064718, -0.0011382, 0.00012711, -7.9812e-06, 2.1928e-07, -6.411e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9378, 0.6578, 1.55),  # 1
    (4.3372, 0.0752, None),
    (2.9414, 0.25, 1.67),
    (1.7626, 0.1549, None),
    (2.2075, 0.603, 1.55),  # 5
    (21.015, 0.0024, None),
    (0.0, 0.4315, None),
    (133.6915, 0.2889, 1.67),
    (26.4736, 0.2055, None),
    (48.5885, 0.3, 1.55),  # 10
    (-100.387, 0.1721, None),
    (4.911, 0.4348, 1.55),
    (-17.4671, 0.2317, None),
    (48.7535, 0.4, 1.54),
    (1.6484, 0.2134, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.55, None),  # 17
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
