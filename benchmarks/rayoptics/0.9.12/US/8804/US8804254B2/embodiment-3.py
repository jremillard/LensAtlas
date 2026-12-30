"""Miniature camera lens, 5 elements, 6.027 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.0033623, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-6.4484, 0.0098646, -0.0083812, 0.0033896, -0.00078633, 8.0759e-05, 0.0),
    3: (-9.7224, 0.01081, -0.0061603, 0.0011717, -2.4139e-06, 0.0, 0.0),
    4: (-1.5699, -0.0277, 0.0123, -0.0047933, 0.00115, -0.00013477, 0.0),
    5: (0.0, -0.0065079, 0.0027239, 7.0239e-05, 4.1618e-05, -2.0729e-05, 0.0),
    6: (0.0, -0.00052752, -0.00068032, -0.00034845, 0.00020978, -8.5076e-06, 0.0),
    7: (0.1681, 0.0326, -0.0014164, -0.00017311, 4.5567e-05, -3.1961e-06, 0.0),
    8: (-2.3537, 0.00014097, 0.0014685, 6.2108e-05, -4.0905e-05, 1.584e-06, 1.7365e-07),
    9: (-5.2912, -0.0183, 0.0013137, -2.8475e-05, 0.0, 0.0, 0.0),
    10: (-5.7931, -0.0094451, 0.00068351, -4.6468e-05, 1.3559e-06, -1.19427e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-400.0, 2.187, 1.5346),  # 1
    (-3.4091, 0.3728, None),
    (5.366, 0.6639, 1.634),
    (2.2956, 0.3238, None),
    (6.6288, 0.6825, 1.5346),  # 5
    (-16.3429, 1.6121, None),
    (-2.7222, 0.6456, 1.5346),
    (-1.5772, 0.0569, None),
    (5.6191, 1.4146, 1.5346),
    (1.7763, 0.62, None),  # 10
    (0.0, 0.3, 1.5167),
    (0.0, 1.1515, None),  # 12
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
