"""Wide-angle lens, 6 elements, 1.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.093  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (87.9698, 0.0013244, -8.4748e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0099, 0.0048378, -0.0040617, 0.00067462, -0.00039563, 0.00023919, -5.1832e-05, 3.707e-06),
    3: (-1.519, 0.0079748, -0.028235, 0.0071225, 0.0, 0.0, 0.0, 0.0),
    4: (-0.357, 0.061067, -0.17855, 0.90098, -2.5846, 4.3361, -3.8376, 1.4289),
    6: (10.2988, 0.03513, -0.76033, 5.1901, -19.844, 42.853, -48.853, 22.842),
    7: (2.7794, -0.10139, 0.07218, -0.066468, 0.033191, -0.0027271, -0.00528, 0.0014972),
    8: (-10.5, -0.021937, 0.0092403, -0.0071318, 0.0035333, -0.00073663, 4.9424e-05, 1.2331e-06),
    9: (-99.99, 0.021904, -0.051896, 0.031666, -0.012979, 0.0036882, -0.00059368, 3.9621e-05),
    10: (-48.0595, 0.050548, -0.050213, 0.019444, -0.0042808, 0.00069443, -0.00010762, 9.0469e-06),
    11: (2.8752, -0.0082343, 0.010764, -0.0078021, 0.0038916, -0.0010467, 0.00013573, -6.7597e-06),
    12: (-4.0337, -0.0053153, -0.0038325, 0.001888, -0.00050345, 7.3771e-05, -5.326e-06, 1.4915e-07),
    13: (-0.5257, -0.054109, 0.010305, -0.0019057, 0.00018091, -6.6794e-06, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (53.4368, 0.9668, 1.53),  # 1
    (1.7253, 1.199, None),
    (1.986, 0.4647, 1.62),
    (1.5632, 0.5686, None),
    (0.0, 0.0559, None),  # 5
    (-34.934, 1.0947, 1.53),
    (-2.8994, 0.4084, None),
    (2.6873, 0.912, 1.53),
    (-90.0, 0.4532, None),
    (-3.9711, 0.65, 1.53),  # 10
    (-5.2794, 0.3328, None),
    (1.5479, 1.1393, 1.53),
    (2.314, 0.5906, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9445, None),  # 15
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
