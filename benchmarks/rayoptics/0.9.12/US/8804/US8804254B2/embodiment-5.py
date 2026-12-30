"""Miniature camera lens, 5 elements, 6.693 mm, f/3.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.0031042, 0.00019145, -3.8951e-05, 4.2948e-06, 0.0, 0.0),
    2: (-5.408, 0.0096983, -0.0079283, 0.0034219, -0.00083443, 8.731e-05, 0.0),
    3: (-9.2425, 0.0113, -0.0052551, 0.0012152, -0.0001842, 0.0, 0.0),
    4: (-1.573, -0.0276, 0.0128, -0.0047722, 0.0011276, -0.00013477, 0.0),
    5: (0.0, -0.00597, 0.0023149, -4.0371e-05, 6.8928e-05, -2.0729e-05, 0.0),
    6: (0.0, -0.00019031, -0.00077265, -0.00046048, 0.000176, -8.5075e-06, 0.0),
    7: (0.1569, 0.0291, -0.0011831, -0.00011022, 4.006e-05, -4.927e-06, 0.0),
    8: (-2.2085, 0.0021135, 0.0014212, 4.8726e-05, -4.0643e-05, 1.6181e-06, 1.63e-07),
    9: (-5608.824, -0.0164, 0.0012493, -2.632e-05, 0.0, 0.0, 0.0),
    10: (-9.3299, -0.0091806, 0.00066049, -4.5003e-05, 1.4986e-06, -2.0502e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-21.5966, 2.0589, 1.5346),  # 1
    (-3.1297, 0.4087, None),
    (5.8655, 0.7924, 1.634),
    (2.3344, 0.3575, None),
    (6.5901, 0.8856, 1.5346),  # 5
    (-7.734, 1.6752, None),
    (-2.6067, 0.63, 1.5346),
    (-1.715, 0.1735, None),
    (-196.6536, 1.785, 1.5346),
    (2.7, 0.7, None),  # 10
    (0.0, 0.3, 1.5167),
    (0.0, 0.8842, None),  # 12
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
