"""Miniature camera lens, 6 elements, 5.462 mm, f/1.851. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7575, 0.0055275, 0.048305, -0.12575, 0.19501, -0.18161, 0.10486, -0.037013, 0.0074041, -0.00065205),
    2: (0.0, -0.039097, -0.0036171, 0.16776, -0.37572, 0.44631, -0.32007, 0.13822, -0.033074, 0.0033601),
    3: (0.0, -0.056885, -0.023294, 0.30045, -0.67854, 0.86129, -0.6741, 0.32102, -0.085278, 0.0096758),
    4: (0.0, -0.030807, 0.098378, -0.27096, 0.64293, -0.94847, 0.87072, -0.48414, 0.14993, -0.019838),
    5: (0.0, -0.07023, 0.09604, -0.29862, 0.59513, -0.75026, 0.59559, -0.28675, 0.07637, -0.0085948),
    6: (0.0, -0.15261, 0.17384, -0.26224, 0.30645, -0.24315, 0.13337, -0.048044, 0.0099696, -0.00088499),
    7: (0.0, -0.14955, 0.17918, -0.20493, 0.19588, -0.11726, 0.042336, -0.0090537, 0.0010595, -5.2359e-05),
    8: (0.0, -0.45365, 0.76817, -0.78162, 0.50917, -0.21504, 0.05838, -0.0098163, 0.00093072, -3.8131e-05),
    9: (0.0, -0.45072, 0.79956, -0.81099, 0.51701, -0.21775, 0.060681, -0.01078, 0.0011035, -4.9327e-05),
    10: (0.0, -0.12677, 0.20359, -0.17162, 0.084892, -0.026764, 0.0054609, -0.00069871, 5.0877e-05, -1.6029e-06),
    11: (-1.0, -0.12485, 0.050004, -0.013159, 0.0008337, 0.00050896, -0.00014735, 1.7348e-05, -9.8076e-07, 2.1932e-08),
    12: (-4.9136, -0.05657, 0.022037, -0.006431, 0.0012628, -0.00016853, 1.5014e-05, -8.4274e-07, 2.6605e-08, -3.5675e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.002, 0.863, 1.5444),  # 1
    (7.407, 0.062, None),
    (3.526, 0.25, 1.67),
    (2.385, 0.634, None),
    (16.417, 0.365, 1.5346),  # 5
    (13.906, 0.192, None),
    (-17.887, 0.841, 1.5661),
    (-13.521, 0.104, None),
    (5.382, 0.43, 1.67),
    (17.585, 0.751, None),  # 10
    (4.626, 0.864, 1.5346),
    (1.934, 0.6, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.334, None),  # 14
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
