"""Miniature camera lens, 7 elements, 2.2 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.440136, 0.005715, -3.23e-05, 0.000163, -2.86e-05),
    6: (6.848888, 0.02412, -0.00466, 0.000627, -0.00046),
    7: (6.135658, 0.010521, -0.00776, 0.000145, -0.00032),
    8: (1.33456, 0.002348, -0.00388, 0.001091, -0.00022),
    10: (15.0, 0.006184, -0.00117, 0.0, 0.0),
    11: (-2.49737, -0.00795, 0.000652, 0.0, 0.0),
    12: (-4.74098, 0.003907, -0.00026, -5.16e-06, 1.85e-07),
    13: (0.30031, -0.02091, 0.004831, -0.00049, 2.37e-05),
    14: (0.763848, -0.00098, 0.000503, 1.71e-06, 5.83e-06),
    15: (18.52056, 0.017304, -0.00311, 0.000286, -1.1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.493, 1.26, 1.7725),  # 1
    (3.17, 2.2251, None),
    (-55.8621, 0.7, 1.6204),
    (2.901, 0.4724, None),
    (4.4159, 2.0, 1.632),  # 5
    (-8.5489, 0.2, None),
    (-8.5, 0.8, 1.632),
    (10.3259, 0.2, None),
    (0.0, 0.2, None),
    (9.4642, 2.6, 1.4971),  # 10
    (-2.919, 0.11, None),
    (4.9209, 3.1536, 1.5311),
    (-4.9271, 0.1, None),
    (-4.25, 0.95, 1.632),
    (-27.4167, 1.1415, None),  # 15
    (0.0, 0.8, 1.5167),
    (0.0, 1.2769, None),  # 17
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
