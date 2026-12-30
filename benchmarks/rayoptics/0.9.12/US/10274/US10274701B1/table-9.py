"""Miniature camera lens, 7 elements, 3.963 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (1.0225, -0.005044215, 0.046403335, -0.16768804, 0.26715726, -0.22333667, 0.095281005, -0.015519434),
    2: (57.38, -0.095972798, 0.25491605, -0.37214743, 0.353264, -0.18805984, 0.052356872, -0.00636),
    3: (6.4278, -0.29668888, 0.50092846, -0.77049047, 0.86599611, -0.63801018, 0.27856443, -0.056899033),
    4: (1.9826, -0.26350895, 0.42225426, -0.78925078, 1.084051, -0.94354076, 0.46754215, -0.097381856),
    5: (8.2578, -0.0778165, 0.006092812, -0.068076663, 0.07514542, -0.051586666, 0.021247571, -0.00289),
    6: (25.74, -0.030183801, -0.023772122, -0.0700966, 0.078491973, -0.051767006, 0.019396212, -0.00364),
    7: (-42.95, -0.098636791, 0.005309719, -0.058009728, 0.086245065, -0.047629032, 0.019177026, -0.00395),
    8: (12.314, -0.1855899, 0.087909789, -0.12140771, 0.097113147, 0.0488175, -0.081276244, 0.025744409),
    9: (5.0429, -0.032101328, 0.01668229, -0.25169981, 0.3941998, -0.24096782, 0.053783984, -0.00253),
    10: (89.798, 0.037905276, -0.19408403, 0.19198552, -0.11110244, 0.0420241, -0.009500296, 0.000977),
    11: (-11.653, 0.15136737, -0.22727903, 0.15871533, -0.080210139, 0.023222568, -0.00298, 7.63e-05),
    12: (-199.52, 0.099349946, -0.07848887, 0.016823577, -0.00173, 8.07e-05, -6.86e-07, 1.11e-06),
    13: (-87.385, -0.3106009, 0.14781807, -0.034598869, 0.004189168, -0.000126, -2.33e-05, 1.76e-06),
    14: (0.081179, -0.28116224, 0.15869563, -0.065276916, 0.018175721, -0.00309, 0.000285, -1.09e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.056, 0.559, 1.555),  # 1
    (13.287, 0.037, None),
    (3.634, 0.221, 1.6355),
    (2.434, 0.346, None),
    (4.198, 0.345, 1.7564),  # 5
    (6.584, 0.276, None),
    (-2.461, 0.368, 1.5449),
    (-4.753, 0.037, None),
    (-6.075, 0.248, 1.6355),
    (-25.778, 0.037, None),  # 10
    (1.315, 0.622, 1.5449),
    (3.825355, 0.733, None),
    (-36.83015, 0.448, 1.706),
    (3.88976, 0.056, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.536604, None),  # 16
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
