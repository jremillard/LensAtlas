"""Miniature camera lens, 4 elements, 3.04 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-18.8168, 0.72866, -2.41, 6.8803, -13.556, 15.099, -7.3163, 0.0, 0.0, 0.0),
    3: (-50.4026, -0.20344, -0.18575, 0.22806, -0.3921, 0.84204, -0.73847, 0.0, 0.0, 0.0),
    4: (-2.0565, -0.25403, -0.17681, 0.43399, 0.51446, -1.0714, 0.4556, 0.0, 0.0, 0.0),
    5: (-9.3033, -0.035039, 0.01951, -0.051609, 0.96597, -1.4592, 0.77828, 0.0, 0.0, 0.0),
    6: (4.6909, 0.0047412, -0.089438, -0.1132, -1.1347, 5.1729, -9.3406, 8.1728, -2.8308, 0.0),
    7: (-4.5359, -0.26715, 0.71094, -2.1289, 3.7707, -4.0481, 2.5376, -0.80632, 0.092285, 0.0),
    8: (5.9985, -0.10627, -0.24778, 0.39789, -0.26203, 0.10656, -0.029992, 0.0056033, -0.00056212, 1.6782e-05),
    9: (-5.817, -0.17681, 0.10511, -0.04561, 0.0099957, 0.0016614, -0.0021138, 0.00072542, -0.0001205, 8.1804e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1606, None),  # 1
    (1.4418, 0.7301, 1.55),
    (-2709.3893, 0.1544, None),
    (-8.7409, 0.3145, 1.65),
    (6.5108, 0.3832, None),  # 5
    (-4.225, 0.7586, 1.55),
    (-0.708, 0.1518, None),
    (146.2394, 0.3, 1.56),
    (0.7341, 0.4146, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.4229, None),  # 11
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
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
