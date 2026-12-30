"""Miniature camera lens, 5 elements, 4.212 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.7479079, 0.32599645, -0.20314144, 0.16827661, 0.0039390055, -0.039073175, -0.013573368),
    2: (-11.0, 0.10565895, -0.12898101, 0.1962607, -0.20021348, 0.050960716, 0.072142391),
    3: (9.0, 0.080739503, 0.0056175812, 0.16603389, -0.67511992, 1.1101817, -0.46426637),
    4: (8.9369397, 0.020029302, 0.09638121, 0.031738336, -0.022912745, 0.48862029, 0.039064466),
    6: (-8.1849228, -0.06874559, -0.34130743, 0.91904077, -0.99744367, 0.23107514, 0.0),
    7: (6.6732186, 0.056707326, -0.067285955, 0.14430643, -0.042607641, 0.010424032, 0.0),
    8: (-3.779729, 0.040581377, -0.053370313, -0.17758507, 0.20410163, -0.10597335, 0.017025259),
    9: (-5.0141873, 0.017417825, 0.018553339, -0.079231391, 0.043813715, -0.010977041, 0.00044280873),
    10: (-11.0, -0.001024301, -0.037814154, 0.032220461, -0.011739444, 0.0019022359, -0.00011268871),
    11: (-11.000009, -0.073971505, 0.036781902, -0.015369751, 0.0042119536, -0.0006730963, 4.2571818e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.21939, 0.634, 1.5434),  # 1
    (-16.01034, 0.024, None),
    (-22.66325, 0.2, 1.63551),
    (3.35058, 0.056, None),
    (0.0, 0.325, None),  # 5
    (-2.72872, 0.605, 1.63551),
    (-3.12683, 0.472, None),
    (-1.45769, 0.337, 1.5434),
    (-1.29326, 0.735, None),
    (-11.48373, 0.202, 1.5434),  # 10
    (2.2464, 0.5, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.016, None),  # 13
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
