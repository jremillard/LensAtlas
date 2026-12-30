"""Camera lens, 6 elements, 9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.45  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-7.978, 0.0004561, -5e-05, 1e-06, -1.29e-08, 5.475e-11),
    2: (-0.5371, -0.002778, -2.1e-05, 3e-06, -7.101e-08, 4.948e-10),
    3: (0.0, -0.0006283, 6e-06, 0.0, 0.0, 0.0),
    4: (0.0, -0.0003363, 4e-06, 0.0, 0.0, 0.0),
    8: (0.0, 6.3e-05, 1e-06, 0.0, 0.0, 0.0),
    9: (0.0, 0.0006774, -1e-06, 0.0, 0.0, 0.0),
    10: (0.0, -0.0006715, 1e-05, 0.0, 0.0, 0.0),
    11: (0.0, -0.0008695, 9e-06, 0.0, 0.0, 0.0),
    12: (0.0, -0.0002485, 4e-06, -1.885e-07, 4.251e-09, 0.0),
    13: (-2.949, -0.001452, 6.7e-05, -2e-06, 2.255e-08, -6.247e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.013, 4.236, 1.808),  # 1
    (4.388, 2.51, None),
    (224.749, 2.382, 1.537),
    (13.408, 2.884, None),
    (26.967, 4.493, 1.804),  # 5
    (-15.477, 3.874, None),
    (0.0, 3.558, None),
    (10.406, 2.919, 1.537),
    (-7.883, 0.2, None),
    (-13.017, 3.494, 1.639),  # 10
    (9.28, 1.301, None),
    (10.046, 4.489, 1.589),
    (-19.61, 3.438, None),
    (0.0, 0.58, 1.517),
    (0.0, 0.15, None),  # 15
    (0.0, 0.5, 1.517),
    (0.0, 0.54, None),  # 17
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
