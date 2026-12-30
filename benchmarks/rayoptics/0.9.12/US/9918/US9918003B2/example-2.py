"""Miniature camera lens, 6 elements, 5.2 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (-90.0, 0.00168209, 2.18378e-05),
    2: (1.56201, 0.000231919, 2.49857e-05),
    3: (15.6344, -0.00230989, -0.000390307),
    4: (-90.0, 0.000876797, -0.000309096),
    6: (-90.0, 0.000722417, 0.000169814),
    7: (-52.8938, 0.00320245, 0.00026331),
    8: (-33.1531, 0.0033248, -1.76152e-05),
    9: (-1.14135, -0.000815775, 3.19305e-06),
    10: (-8.67401, 0.00226418, -0.000363267),
    11: (2.68548, -0.00216758, -4.66522e-05),
    12: (90.0, -0.00867976, 0.000691067),
    13: (-5.35623, 0.000973749, 0.000724657),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-42.834, 1.3, 1.72916),  # 1
    (3.863, 1.95, None),
    (10.061, 1.4, 1.5924),
    (-254.805, 0.97, None),
    (0.0, 0.2, None),  # 5
    (60.619, 0.8, 1.80518),
    (15.022, 0.2, None),
    (12.585, 1.2, 1.64),
    (-6.869, 1.35, None),
    (6.405, 1.8, 1.5924),  # 10
    (-9.227, 1.28, None),
    (42.308, 1.0, 1.84666),
    (4.861, 4.541547, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
