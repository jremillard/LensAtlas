"""Miniature camera lens, 6 elements, 5.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.2788, 0.008295, 0.004148, -0.00562, 0.016726, -0.01977, 0.011831, -0.00288, 0.0, 0.0),
    4: (-99.0, -0.00301, 0.12975, -0.19918, 0.15679, -0.06286, 0.004931, 0.003123, 0.0, 0.0),
    5: (88.1047, -0.10107, 0.36352, -0.61741, 0.62974, -0.37504, 0.11554, -0.01143, 0.0, 0.0),
    6: (-11.4622, 0.020446, 0.085194, -0.08147, -0.24986, 0.66525, -0.60008, 0.1944, 0.0, 0.0),
    7: (-15.22, -0.14854, -0.0191, 0.79712, -5.6448, 18.782, -40.569, 55.723, -43.031, 13.774),
    8: (-90.5994, -0.59725, 3.2551, -14.88, 54.157, -149.02, 278.76, -327.51, 217.25, -62.199),
    9: (-32.4972, -0.46046, 1.8106, -4.5956, 6.729, -7.3016, 6.1585, -2.8038, 0.0, 0.0),
    10: (99.0, -0.25376, 0.78356, -1.5539, 1.9312, -1.3828, 0.50621, -0.07054, 0.0, 0.0),
    11: (-86.7239, -0.20529, 0.29671, -0.35643, 0.32706, -0.20614, 0.085622, -0.02231, 0.003291, -0.00021),
    12: (4.4489, -0.09736, 0.072309, -0.04766, 0.022889, -0.00745, 0.001545, -0.00019, 1.02e-05, -8.9e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.1985, 0.23, 1.55),  # 1
    (-4.9885, 0.1384, None),
    (1.4744, 0.9781, 1.55),
    (1000.0, 0.0792, None),
    (15.787, 0.2008, 1.66),  # 5
    (2.3545, 0.7719, None),
    (-3.0483, 0.2157, 1.65),
    (-2.9385, 0.0816, None),
    (-4.6321, 0.2, 1.55),
    (-73.903, 0.944, None),  # 10
    (-5.0528, 0.7755, 1.65),
    (-6.8151, 0.2894, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6453, None),  # 14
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
