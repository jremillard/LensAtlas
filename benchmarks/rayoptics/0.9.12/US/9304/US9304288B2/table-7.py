"""Miniature camera lens, 5 elements, 3.97 mm, f/2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -0.048048, -0.010367, 0.00067176, -0.0039965, 0.0, 0.0),
    3: (0.0, 0.07771, -0.11604, 0.099346, -0.044637, 0.0, 0.0),
    4: (0.0, -0.0038916, -0.025531, 0.024601, -0.026744, 0.0, 0.0),
    5: (0.0, -0.17769, 0.11363, -0.067216, 0.0008196, 0.0, 0.0),
    6: (0.0, -0.053826, 0.019384, 0.021282, -0.016061, 0.0, 0.0),
    7: (0.0, -0.0029277, -0.031692, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 0.016411, 0.043711, -0.098955, 0.066148, -0.022249, 0.0),
    9: (-3.6247, -0.064624, 0.06551, -0.03033, 0.0084499, -0.00081306, 0.0),
    10: (0.0, -0.096601, 0.028802, -0.0065913, 0.00084545, 0.0, 0.0),
    11: (-5.7332, -0.071532, 0.0279, -0.0085589, 0.0016037, -0.00017412, 8.3609e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (-1000.0, 0.729, 1.531),
    (-1.985, 0.208, None),
    (5.236, 0.4, 1.632),
    (1.622, 0.174, None),  # 5
    (2.741, 0.786, 1.531),
    (57.409, 0.485, None),
    (-3.33, 0.752, 1.531),
    (-0.999, 0.249, None),
    (20.583, 0.5, 1.531),  # 10
    (1.036, 0.316, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.847, None),  # 13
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
