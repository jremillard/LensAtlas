"""Wide-angle lens, 5 elements, 1.61 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.08  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 0.11848, -0.079273, 0.047614, -0.020567, 0.0056172, -0.00084995, 5.3751e-05),
    2: (0.0, 0.21965, -0.099613, 0.16577, -0.13264, 0.11239, -0.035806, 0.0045041),
    4: (0.0, -0.012605, -0.0358, 0.042572, -0.028874, 0.0081222, 0.00024475, -0.00031358),
    5: (0.0, -0.015651, -0.0029704, 0.00058594, 5.7354e-05, -0.00064042, 0.00028798, -4.341e-05),
    6: (0.0, -0.014415, 0.0064902, -0.0012483, -4.1058e-05, -7.0651e-06, 9.1261e-06, -7.9786e-07),
    7: (0.0, -0.012859, -0.017905, 0.014351, -0.0051431, 0.000928, -8.4005e-05, 3.1848e-06),
    8: (0.0, 0.041991, -0.038691, 0.017844, -0.0054871, 0.0010104, -8.54e-05, 1.8279e-06),
    9: (0.0, 0.11346, -0.10896, 0.06334, -0.023718, 0.0054211, -0.00066174, 3.3489e-05),
    10: (0.0, 0.064989, -0.11895, 0.066043, -0.031895, 0.010151, -0.0016932, 0.0001104),
    11: (0.0, 0.054725, -0.058346, 0.0074827, 0.0031368, -0.0012095, 0.00015307, -6.936e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.6501, 0.5375, 1.53),  # 1
    (1.9094, 0.5956, None),
    (0.0, 0.1393, None),
    (43.4512, 1.8791, 1.62),
    (-2.3474, 0.05, None),  # 5
    (4.344, 0.9139, 1.53),
    (6.2918, 0.2697, None),
    (4.9214, 0.8831, 1.62),
    (-5.3467, 0.1352, None),
    (2.2096, 0.7913, 1.53),  # 10
    (2.5726, 0.464, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5399, None),  # 13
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
