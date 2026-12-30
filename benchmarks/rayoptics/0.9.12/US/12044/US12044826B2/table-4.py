"""Miniature camera lens, 5 elements, 5.08 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.2, 0.0040314, 0.0049948, -0.0072441, 0.0063534, 0.0017771, -0.0086313, 0.006949, -0.002316, 0.00024551),
    2: (10.703, -0.033198, 0.024065, -0.040168, 0.11761, -0.24163, 0.30093, -0.22232, 0.089694, -0.015266),
    3: (61.07, -0.063433, 0.064056, -0.026179, 0.028603, -0.083577, 0.12647, -0.10233, 0.043724, -0.0079149),
    4: (8.2349, -0.043058, 0.070605, -0.1056, 0.33829, -0.77148, 1.0624, -0.86391, 0.38528, -0.072706),
    5: (-98.3446, -0.057711, -0.00055868, -0.0084834, 0.048575, -0.13248, 0.17869, -0.12867, 0.046914, -0.0062578),
    6: (7.7142, -0.048875, -0.017561, 0.058957, -0.11885, 0.14475, -0.10945, 0.050163, -0.012773, 0.0013974),
    7: (-37.5509, 0.0072775, -0.019088, 0.012562, -0.008488, 0.0036905, -0.001008, 0.00017011, -1.5899e-05, 6.2023e-07),
    8: (99.0, -0.00064473, 0.00073197, -0.00054834, -0.00062016, 0.00040596, -9.8624e-05, 1.2274e-05, -7.8911e-07, 2.0945e-08),
    9: (-49.2259, -0.11327, 0.024988, -0.0010622, -0.00043049, 9.6034e-05, -1.0016e-05, 6.0569e-07, -2.0491e-08, 3.0106e-10),
    10: (-5.7775, -0.054497, 0.016098, -0.0036196, 0.00057163, -5.907e-05, 3.6335e-06, -1.1321e-07, 9.9332e-10, 1.5761e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9703, 0.6823, 1.55),  # 1
    (8.6229, 0.1736, None),
    (10.8217, 0.2605, 1.67),
    (4.0504, 0.4823, None),
    (-17.4661, 0.68, 1.57),  # 5
    (-6.89, 0.7382, None),
    (6.3876, 0.6728, 1.55),
    (-50.0, 0.7697, None),
    (4.5797, 0.5992, 1.54),
    (1.5844, 0.415, None),  # 10
    (0.0, 0.2963, 1.52),
    (0.0, 0.3701, None),  # 12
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
