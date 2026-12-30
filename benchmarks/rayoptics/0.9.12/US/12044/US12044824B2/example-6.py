"""Telephoto lens, 4 elements, 9.43 mm, f/3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.46357, 0.00020857, 0.0011176, 0.00018245, -6.2975e-05, -2.2944e-05, 2.2936e-05, 5.7898e-06),
    2: (99.774, -0.0046976, 0.0074432, -0.0025782, 0.00043969, 0.00010989, 0.0, 0.0),
    4: (68.67, -0.0049354, 0.0057389, -0.0033121, 0.00028879, 5.4701e-05, 0.0, 0.0),
    5: (-29.247, 0.02371, 0.0056531, -0.0083346, 0.0021383, -0.00060389, -2.0421e-05, 6.5113e-05),
    6: (-7.4591, -0.09294, 0.020916, 0.0025437, -0.0040562, 0.00072016, -0.00083934, 0.00043033),
    7: (-2.5918, -0.068523, 0.029256, -0.010542, 0.0052417, -0.0015831, -0.00063654, 0.00039285),
    8: (99.774, 0.0046976, -0.0074432, 0.0025782, -0.00043969, -0.00010989, 0.0, 0.0),
    9: (-0.46357, -0.00020857, -0.0011176, -0.00018245, 6.2975e-05, 2.2944e-05, -2.2936e-05, -5.7898e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.403, 0.686, 1.54),  # 1
    (-17.467, 0.101, None),
    (0.0, 0.156, None),
    (17.173, 0.624, 1.66),
    (5.06, 0.583, None),  # 5
    (1.922, 0.433, 1.54),
    (1.009, 0.807, None),
    (17.467, 0.686, 1.54),
    (-3.403, 3.992, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 2.0, None),  # 11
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
