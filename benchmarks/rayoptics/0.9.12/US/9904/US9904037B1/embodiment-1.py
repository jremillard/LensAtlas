"""Miniature camera lens, 6 elements, 3.988 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.9763, 0.068125, 0.053509, -0.28436, 0.67974, -0.86566, 0.50416, -0.11789),
    2: (60.352, -0.1158, 0.029721, 0.20963, -0.47555, 0.19468, 0.16465, -0.11606),
    3: (-100.57, -0.1771, 0.34411, -0.18582, -0.061239, -0.12797, 0.45831, -0.24532),
    4: (-0.86573, -0.10705, 0.31634, -0.1685, -0.14385, 0.26882, -0.0093774, -0.024131),
    5: (-30.046, -0.084453, 0.00089965, -0.10147, 0.11206, -0.038137, -0.12461, 0.0017265),
    6: (54.292, -0.049085, -0.075982, -0.14729, 0.17602, -0.13534, -0.0065899, -0.031339),
    7: (-17.953, -0.077392, 0.084726, -0.5176, 0.53158, -0.53961, 0.33681, -0.33096),
    8: (-3.4515, -0.019555, -0.04772, 0.057993, -0.11817, 0.06697, -0.046385, 0.027712),
    9: (-67.24, -0.3453, 0.040363, -0.0058367, -0.010684, 0.0065808, 0.0072685, -0.0078924),
    10: (-95.912, -0.02116, -0.038629, 0.021828, -0.0045405, 0.0017801, -0.00063744, -2.5814e-06),
    11: (-4.4107, 0.051014, -0.021217, 0.0081338, -0.00081091, -0.00016052, -1.4784e-05, 1.1016e-05),
    12: (-101.24, -0.056394, -0.0093387, 0.0066704, -0.0015363, 0.00021731, -2.7629e-05, 5.3792e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.39181, 0.595, 1.5441),  # 1
    (8.70713, 0.121, None),
    (31.18621, 0.236, 1.651),
    (4.31137, 0.337, None),
    (7.63674, 0.281, 1.5441),  # 5
    (-9.443, 0.483, None),
    (-1.66949, 0.235, 1.651),
    (-2.38997, 0.037, None),
    (4.95101, 0.235, 1.5441),
    (-3.65731, 0.288, None),  # 10
    (-1.67187, 0.234, 1.5352),
    (4.44911, 0.198, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.61, None),  # 14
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
