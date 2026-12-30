"""Miniature camera lens, 6 elements, 4.576 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.205377, -0.00759726, -0.00816139, 0.00175949, -0.00181027, 0.0, 0.0),
    3: (49.999317, -0.0175989, -0.00773962, -0.000193227, -0.000302134, 0.0, 0.0),
    4: (49.760527, -0.00263592, -0.00940957, -0.00241494, 0.00127018, 0.0, 0.0),
    5: (7.11997, 0.0278392, -0.0218658, -0.00110958, 0.00133444, 0.0, 0.0),
    6: (1.22896, 0.00666862, -0.014755, 0.00050814, -0.000197833, 0.0, 0.0),
    7: (0.455917, -0.0348702, 0.0089964, -0.00223088, -0.000169705, 0.0, 0.0),
    8: (-0.497205, 0.0492595, -0.0044699, 0.000796647, 0.000254373, 0.0, 0.0),
    9: (-0.607712, 0.00229633, 0.00178339, 2.7902e-05, 5.72852e-05, 0.0, 0.0),
    10: (-5.968629, -0.00573944, 0.00077962, -0.000123381, -1.65884e-05, -1.82854e-07, -2.66849e-08),
    11: (-41.523474, 0.0128628, -0.00110319, -9.63076e-05, -3.16021e-06, 2.68034e-07, 8.36253e-08),
    12: (1.32977, -0.0108984, 0.000708241, 5.71131e-05, 2.06375e-06, -1.17827e-07, -3.44014e-08),
    13: (-8.098738, -0.00600694, -0.000113742, 2.02838e-05, 4.03104e-07, -1.16751e-08, -6.5555e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3154, None),  # 1
    (4.0076, 0.6718, 1.565),
    (-18.8754, 0.6007, None),
    (-11.2226, 0.4307, 1.565),
    (-4.8378, 0.1827, None),  # 5
    (-5.8904, 0.5415, 1.565),
    (-3.4074, 0.1842, None),
    (-1.54, 0.7749, 1.65),
    (-3.3776, 0.1633, None),
    (3.016, 1.1819, 1.565),  # 10
    (-4.4246, 0.5194, None),
    (-6.9055, 0.4359, 1.514),
    (2.2517, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.4626, None),  # 15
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
