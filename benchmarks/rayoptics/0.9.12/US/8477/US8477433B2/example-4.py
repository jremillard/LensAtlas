"""Miniature camera lens, 4 elements, 3.83 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-1.31887, 0.0527913, -0.259452, 1.17697, -2.83482, 3.55878, -2.46838, 0.696371, 0.0, 0.0),
    3: (-76.3063, 0.00404736, -0.24475, 1.04745, -2.7891, 3.79706, -2.84004, 0.698691, 0.0, 0.0),
    4: (50.7128, 0.14496, -0.516446, 1.72345, -3.51416, 3.97676, -2.60283, 0.874495, 0.0, 0.0),
    5: (-2.87342, 0.160686, -0.739861, 2.68256, -5.57592, 6.50857, -3.91695, 0.965771, 0.0, 0.0),
    6: (90.0, -0.0732394, 0.195516, -0.435508, 0.513482, -0.353033, 0.130791, -0.0211861, 0.0, 0.0),
    7: (-3.51112, -0.277354, 0.742151, -1.12902, 0.958337, -0.457386, 0.114987, -0.0117858, 0.0, 0.0),
    8: (-2.71433, -0.731824, 1.76336, -2.75621, 2.67601, -1.6299, 0.625357, -0.146667, 0.0191975, -0.00107478),
    9: (-20.566, 0.011437, -0.148132, 0.171865, -0.11051, 0.0442576, -0.0112521, 0.00176018, -0.000154342, 5.80638e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.095, None),  # 1
    (1.71609, 0.693, 1.514),
    (-5.647, 0.077, None),
    (-6.9097, 0.25, 1.614),
    (5.6603, 1.014, None),  # 5
    (22.2051, 0.958, 1.53),
    (-1.33162, 0.296, None),
    (-2.79984, 0.294, 1.514),
    (1.471, 0.4, None),
    (0.0, 0.3, 1.516),  # 10
    (0.0, 0.299, None),  # 11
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
