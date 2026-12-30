"""Miniature camera lens, 7 elements, 7.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0762, -0.0018946, -0.000834, 0.0006602, -0.00071523),
    3: (25.0, 0.0010631, 0.0001064, -6.02e-05, 0.00054177),
    4: (10.7039, 7.6041e-05, 0.0019828, 0.0019008, 0.00015727),
    5: (3.9518, -0.0021821, 0.0048587, 0.0027304, 0.00089837),
    6: (12.9603, -0.018533, 0.0023804, 0.0022367, 0.0023106),
    7: (-30.0, -0.012573, -0.000908, -0.000812, 0.0017941),
    8: (5.1477, 0.033862, -0.007742, 0.0038802, -0.003416),
    9: (-16.558, -0.00022193, -0.005733, -0.001924, -9.4694e-05),
    10: (25.0, -0.081342, -0.020436, -0.011545, 0.0015771),
    11: (21.616, -0.029546, -0.00716, 7.353e-05, -5.0656e-05),
    12: (-0.2992, 0.015292, 0.0002545, -0.002464, -0.00086741),
    13: (0.399, 0.028771, -0.006249, 0.0003296, 0.00026145),
    14: (-4.2678, -0.0017218, 0.0005101, 0.0002252, -3.0831e-05),
    15: (1.6992, 0.0049621, -0.001315, 7.472e-05, 5.8529e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5136, None),  # 1
    (1.7466, 0.7641, 1.55),
    (67.8628, 0.02, None),
    (10.5869, 0.23, 1.67),
    (2.8429, 0.5196, None),  # 5
    (4.934, 0.2692, 1.64),
    (8.3135, 0.6815, None),
    (-2.9537, 0.2037, 1.55),
    (-5.9596, 0.2886, None),
    (-10.82, 0.22, 1.55),  # 10
    (-8.1677, 0.261, None),
    (-2.6803, 0.3319, 1.64),
    (-2.5201, 1.1069, None),
    (-1.9023, 0.4835, 1.54),
    (-4.5546, 0.7173, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.1226, None),  # 17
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
