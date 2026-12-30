"""Miniature camera lens, 5 elements, 5.702 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0626983, -0.0014143302, -0.00079564963, 0.00017979544, -0.00020075521, 0.0, 0.0),
    2: (1.0, 0.0021751188, -0.00039999603, -0.0002700247, -6.428825e-05, 0.0, 0.0),
    6: (-6.6050264, -0.0025578106, -0.0040410798, 0.0019372969, 0.0002393026, -6.7231162e-05, 0.0),
    7: (-4.5394446, -0.063214397, 0.023311673, -0.0050095158, 0.00049383404, 5.3264947e-05, 0.0),
    8: (-271.91894, -0.037552901, 0.0012475464, 0.004676828, -0.0018439892, 0.00029217581, -1.6536885e-05),
    9: (-8.2808962, -0.028208067, 0.0051888056, -0.00068025761, 4.098379e-05, -9.7971673e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.703, 1.37, 1.589),  # 1
    (-7.804, 0.06, None),
    (64.504, 0.75, 1.697),
    (-3.485, 0.4, 1.62),
    (3.62, 0.6, None),  # 5
    (-7.003, 1.5, 1.53),
    (-1.242, 0.1, None),
    (-6.511, 0.98, 1.53),
    (1.798, 1.0, None),
    (0.0, 0.145, 1.5168),  # 10
    (0.0, 0.71, None),  # 11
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
