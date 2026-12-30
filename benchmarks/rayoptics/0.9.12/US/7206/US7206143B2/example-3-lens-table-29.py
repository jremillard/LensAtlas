"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.6179, -0.0053251, 0.0038359, -0.002908, 0.0),
    4: (0.8234, -0.0087197, 0.016416, -0.0014981, 0.0),
    6: (-2244.48, 0.046521, -0.0098281, 0.00098443, 0.0),
    7: (-7.6779, -0.033112, 0.017012, -0.0011825, 0.0),
    8: (-4.1447, -0.0016308, -0.0044703, 0.00093365, -4.9117e-05),
    9: (-3.2493, -0.0088712, -0.0013958, 0.0001941, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (2.7675, 0.9944, 1.52542),
    (-3.9842, 0.2655, None),
    (-2.9654, 0.6, 1.58423),
    (4.3379, 0.2924, None),  # 5
    (-15.7733, 1.0711, 1.52542),
    (-2.6974, 0.2, None),
    (1.7654, 0.9331, 1.52542),
    (1.5764, 1.5, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.2935, None),  # 11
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
