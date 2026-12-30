"""Miniature camera lens, 6 elements, 4.22 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.5131, 0.19316, -0.22775, 0.39266, -0.59614, 0.67343, -0.51468, 0.24826, -0.06788, 0.007959),
    3: (38.2434, -0.04494, 0.03653, -0.02868, 0.03148, -0.06879, 0.098788, -0.08029, 0.034127, -0.00594),
    4: (-6.0492, -0.06629, 0.092331, -0.10438, 0.22564, -0.45771, 0.58646, -0.43986, 0.17831, -0.03007),
    5: (-21.958, 0.015441, 0.061649, -0.19317, 0.61916, -1.2463, 1.5235, -1.0959, 0.42554, -0.0676),
    6: (-37.6459, -0.06896, 0.094263, -0.42485, 0.99023, -1.4972, 1.3783, -0.72064, 0.17532, -0.00876),
    7: (-68.4382, -0.11736, 0.13756, -0.21059, 0.05619, 0.27849, -0.48987, 0.38168, -0.14948, 0.023961),
    8: (-55.2622, -0.07719, -0.1345, 0.3125, -0.3645, 0.21838, -0.04826, -0.01169, 0.007963, -0.00116),
    9: (-30.9292, -0.05253, -0.11698, 0.24412, -0.26525, 0.17974, -0.0754, 0.018873, -0.00257, 0.000147),
    10: (53.4436, -0.03765, -0.00726, -0.00893, 0.034915, -0.02738, 0.010339, -0.00211, 0.000226, -9.9e-06),
    11: (-5.1546, -0.1073, 0.06884, -0.0413, 0.014144, 0.000789, -0.00192, 0.000535, -6.3e-05, 2.78e-06),
    12: (-1.8707, -0.11531, 0.050632, -0.01483, 0.003543, -0.00061, 6.95e-05, -4.9e-06, 1.91e-07, -3.2e-09),
    13: (-7.7207, -0.06356, 0.025972, -0.00761, 0.001424, -0.00017, 1.09e-05, -3e-07, -3.3e-09, 2.57e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.5171, None),  # 1
    (1.856, 0.7271, 1.55),
    (8.4822, 0.0973, None),
    (7.82, 0.235, 1.67),
    (3.779, 0.4421, None),  # 5
    (15.8959, 0.3592, 1.65),
    (15.1779, 0.2308, None),
    (3.1084, 0.235, 1.67),
    (2.6128, 0.2199, None),
    (-24.4572, 0.9226, 1.55),  # 10
    (-1.4983, 0.6174, None),
    (-8.3208, 0.3971, 1.54),
    (1.7779, 0.3733, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3332, None),  # 15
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
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
