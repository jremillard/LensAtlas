"""Miniature camera lens, 6 elements, 4.6 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.72192, -0.0053635, -0.023169, 0.012546, -0.0183, -0.0031822, 0.0),
    3: (-52.107, -0.048807, -0.033516, 0.018464, -0.011795, 0.0021104, -0.001312),
    4: (6.5829, 0.0040929, -0.023957, 0.023478, 0.0079705, -0.0049849, 0.00047319),
    5: (-10.265, 0.051954, -0.0042236, 0.0034595, 0.0094064, -0.00084772, -0.00062119),
    6: (-8.4833, -0.062508, -0.010093, 0.0018456, -0.0016097, 0.00093955, 0.0),
    7: (0.16343, -0.0044054, 0.00090358, 0.00088614, 0.00060077, 0.00031473, 0.0),
    8: (-0.058095, 0.0042933, 0.002752, 0.00097286, 0.00048845, 0.00025762, 0.0),
    9: (-2.6694, -0.017682, -0.0017749, -0.00058251, 0.00043308, 6.7214e-05, 0.0),
    10: (-25.237, -0.046076, 0.0034302, 0.00044423, -6.848e-05, 4.8582e-06, 0.0),
    11: (-5.2835, -0.041182, 0.0067167, -0.000534, 1.2154e-05, 1.093e-06, 0.0),
    12: (-1.0, -0.0062474, 0.0019342, -0.00011728, -8.4819e-07, 0.0, 0.0),
    13: (-100.0, 0.003949, -0.00021368, -2.3993e-05, -5.0626e-06, 2.0601e-06, -1.58e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.175, None),  # 1
    (2.259, 0.727, 1.544),
    (-7.947, 0.102, None),
    (88.912, 0.3, 1.639),
    (4.133, 0.715, None),  # 5
    (-2.883, 0.888, 1.583),
    (-1.82, 0.116, None),
    (-1.782, 0.443, 1.544),
    (-1.334, 0.222, None),
    (2.268, 0.473, 1.633),  # 10
    (1.023, 0.523, None),
    (48.705, 0.492, 1.535),
    (-64.103, 0.4, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.4, None),  # 15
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
