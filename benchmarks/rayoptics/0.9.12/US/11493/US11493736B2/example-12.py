"""Miniature camera lens, 7 elements, 3.94 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.9208, 0.073377, -0.058549, 0.0, 0.0, 0.0, 0.0),
    3: (-0.7227, -0.043935, -0.025147, -0.01939, -0.0084062, 0.0, 0.0),
    4: (-0.0934, -0.0086126, -0.005102, 0.010029, 0.0, 0.0, 0.0),
    5: (69.4031, -0.14847, 0.11494, 0.0, 0.0, 0.0, 0.0),
    6: (-2.4087, -0.16306, 0.054747, 0.0, 0.0, 0.0, 0.0),
    7: (-2.1997, -0.014603, -0.0023109, 0.0061959, 0.0, 0.0, 0.0),
    8: (-12.7355, -0.060764, 0.073013, 0.020139, -0.017693, 0.0, 0.0),
    9: (52.568, -0.15916, 0.12257, -0.022667, 0.024671, 0.0, 0.0),
    10: (-79.0815, -0.010173, -0.15173, 0.11403, -0.028944, 0.0, 0.0),
    11: (11.9114, 0.028493, -0.14921, 0.074445, -0.011873, 0.0, 0.0),
    12: (-74.1603, 0.23269, -0.26008, 0.16242, -0.079131, 0.021879, -0.0023335),
    13: (66.3152, 0.063943, -0.046966, 0.0075873, -0.0012654, 0.00051295, -6.3556e-05),
    14: (-7.309, -0.16925, 0.0052584, 0.020916, -0.0061345, 0.00070199, -2.9657e-05),
    15: (-4.0109, -0.093256, 0.022699, -0.0030433, 0.00011921, 1.2089e-05, -9.3888e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1777, None),  # 1
    (1.7153, 0.3018, 1.54),
    (1.4632, 0.0817, None),
    (1.625, 0.6215, 1.55),
    (21.4031, 0.0469, None),  # 5
    (3.5837, 0.2864, 1.67),
    (2.4525, 0.2911, None),
    (-8.6712, 0.2791, 1.54),
    (-8.7443, 0.1869, None),
    (4.3575, 0.3166, 1.67),  # 10
    (6.5349, 0.3042, None),
    (-12.4344, 0.5272, 1.55),
    (-19.6927, 0.0913, None),
    (1.9067, 0.7154, 1.54),
    (1.2858, 0.3218, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.4043, None),  # 17
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
