"""Miniature camera lens, 4 elements, 4.33 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.0, -0.0836401, -0.0165856, -0.0580485, -0.0219445, 0.0197261, 0.0, 0.0),
    2: (20.8532, -0.0132167, -0.0759235, -0.0402171, 0.0355208, 0.0, 0.0, 0.0),
    4: (-1.0, 0.113295, -0.0328605, -0.0847061, 0.0998757, -0.0284446, 0.0, 0.0),
    5: (-38.2173, -0.0147887, -0.0155913, -0.0682241, 0.0198242, -0.00795527, 0.0129402, 0.0),
    6: (-1.95347, -0.187789, 0.128567, -0.000973907, -0.0320033, 0.0128878, 0.0, 0.0),
    7: (-1.01089, 0.0469178, 0.0202097, 0.0179616, 0.00140435, -0.0027962, -0.000158698, 0.0),
    8: (-8.32395, -0.0067684, 0.00254808, -0.0006335, 0.000105767, -1.01653e-05, 5.098e-07, -1.21534e-08),
    9: (-1.0, -0.0147002, 0.0021797, -0.000254821, 1.23322e-05, -5.98197e-07, 1.70449e-07, -1.38059e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.8404, 0.419, 1.544),  # 1
    (-6.3054, -0.085, None),
    (0.0, 0.228, None),
    (81.9672, 0.573, 1.544),
    (-4.8063, 0.574, None),  # 5
    (-0.6693, 0.483, 1.634),
    (-1.2761, 0.406, None),
    (2.16034, 1.35, 1.543),
    (11.7092, 1.0, None),
    (0.0, 0.4, 1.516),  # 10
    (0.0, 0.84, None),  # 11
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
print(json.dumps(out))
