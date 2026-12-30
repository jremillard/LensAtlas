"""Miniature camera lens, 5 elements, 3.45 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.7857, 0.0053157, 0.17589, -1.0918, 3.6075, -7.7166, 10.537, -8.9026, 4.2376, -0.86984),
    2: (-41.968, -0.11591, 0.3809, -0.98447, 1.7237, -2.2504, 2.1408, -1.4774, 0.70409, -0.17765),
    3: (12.9328, -0.15931, 0.56466, -1.3654, 2.532, -3.1565, 1.7008, 1.1907, -2.2533, 0.92527),
    4: (0.7209, -0.087975, 0.038522, 1.6711, -10.628, 36.657, -77.624, 100.37, -72.696, 22.737),
    5: (38.3931, -0.15882, 0.51367, -4.2075, 20.913, -66.023, 131.07, -158.48, 106.08, -29.73),
    6: (85.7812, -0.069999, -0.30878, 1.5612, -5.6472, 12.733, -18.27, 16.198, -8.1141, 1.7685),
    7: (21.8523, 0.052519, -0.26802, 0.76083, -1.8845, 2.9213, -2.7592, 1.5321, -0.45452, 0.055331),
    8: (-4.5473, -0.0010248, -0.29509, 0.6968, -0.9706, 0.84768, -0.44899, 0.1403, -0.023916, 0.001723),
    9: (-99.0, -0.24997, 0.081432, -0.016122, 0.03568, -0.029789, 0.011404, -0.0023264, 0.00024744, -1.0842e-05),
    10: (-5.996, -0.13585, 0.072662, -0.030409, 0.009797, -0.0026292, 0.00055755, -8.2677e-05, 7.3548e-06, -2.888e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8675, 0.5705, 1.546),  # 1
    (-21.1821, 0.0672, None),
    (4.0826, 0.3, 1.666),
    (1.8993, 0.2951, None),
    (13.5712, 0.4821, 1.546),  # 5
    (-13.8626, 0.4112, None),
    (-7.538, 0.7216, 1.536),
    (-0.8561, 0.05, None),
    (16.4645, 0.42, 1.546),
    (0.777, 0.3618, None),  # 10
    (0.0, 0.2069, 1.517),
    (0.0, 0.6137, None),  # 12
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
