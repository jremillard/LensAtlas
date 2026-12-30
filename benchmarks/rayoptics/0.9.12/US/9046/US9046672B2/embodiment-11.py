"""Miniature camera lens, 6 elements, 4.28 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.0433, -0.0123, -0.019, -0.00156),
    3: (0.0, -0.152, 0.0133, -0.0343, 0.0234),
    4: (0.0, -0.146, -0.00941, -0.0104, -0.00219),
    5: (0.0, -0.0621, 0.00266, -0.0216, -0.000305),
    6: (0.0, -0.0753, 0.0247, -0.0254, 0.0166),
    7: (0.0, -0.0417, 0.00404, 0.00816, 0.00145),
    8: (0.0, -0.0257, 0.0106, 0.0379, -0.00844),
    9: (0.0, -0.179, 0.0809, -0.0106, 0.00404),
    10: (0.0, -0.155, 0.031, -0.0151, -0.000337),
    11: (0.0, 0.112, -0.077, 0.0217, -0.00236),
    12: (0.0, 0.109, -0.0986, 0.0406, -0.00541),
    13: (0.0, -0.0797, 0.0119, -0.00106, -1.66e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (2.973, 0.527, 1.544),
    (9.332, 0.13, None),
    (6.719, 0.542, 1.544),
    (-2.78, 0.05, None),  # 5
    (-27.423, 0.3, 1.632),
    (3.557, 0.511, None),
    (-2.283, 0.346, 1.566),
    (-3.757, 0.236, None),
    (4.702, 0.894, 1.544),  # 10
    (-1.727, 0.463, None),
    (-1.783, 0.3, 1.514),
    (2.788, 0.3, None),
    (0.0, 0.3, 1.516),
    (0.0, 0.6, None),  # 15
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
