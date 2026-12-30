"""Miniature camera lens, 5 elements, 3.07 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.256, 0.097464, 0.97213, -7.7623, 38.82, -110.15, 163.96, -98.998),
    2: (-25.2247, 0.18914, -0.30115, -0.84802, 6.8059, -28.282, 39.061, -7.8052),
    3: (-23.2158, -0.26939, 1.2497, -14.561, 74.88, -223.95, 338.55, -182.04),
    4: (135.2716, -0.2038, -0.70164, 8.5127, -53.167, 174.62, -293.74, 210.15),
    5: (10497.0708, -0.69573, 0.48616, 0.60678, -11.03, 36.358, -53.173, 28.847),
    6: (-7.256, -0.69545, 1.0049, -1.8922, 2.4665, -1.5797, 0.43782, -0.045835),
    7: (-2.574, -0.22196, 0.22344, -0.2779, 0.14562, -0.018783, -0.0061743, 0.0014189),
    8: (-7.4399, -0.38158, 0.72227, -0.6508, 0.32098, -0.088488, 0.012715, -0.00073509),
    9: (-1.1887, 0.22003, -0.053499, 0.0059791, -0.00035533, 8.7837e-06, 4.9591e-07, 1.9914e-07),
    10: (-789.1518, 0.016302, -0.025234, 0.0063645, -0.00066904, 2.1401e-05, -1.1554e-06, -4.9321e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.0364, 0.4542, 1.5),  # 1
    (2.4796, 0.2029, None),
    (1680.9108, 0.2181, 1.54),
    (-20.8185, 0.2676, None),
    (149.9723, 0.2304, 1.64),  # 5
    (3.573, 0.299, None),
    (2.7603, 0.6616, 1.54),
    (-1.1323, 0.2625, None),
    (-0.77, 0.24, 1.54),
    (13.0166, 0.2053, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3336, None),  # 12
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
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
