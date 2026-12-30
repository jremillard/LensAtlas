"""Miniature camera lens, 6 elements, 3.08 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.4213, -0.014414, 0.12009, 0.019069, -1.6586, 3.7166, -2.7522),
    3: (1.0683, -0.52197, 0.93795, -1.542, 0.20007, 0.66949, -0.34243),
    4: (-5.0103, -0.27619, 0.79882, -1.3619, -0.95462, 3.689, -3.3569),
    5: (-2.3233, -0.15591, 0.29858, -0.62826, 0.40466, -0.22197, 0.044876),
    6: (-2.1551, -0.15091, -0.016846, -0.055774, -0.11381, 0.183, -0.043849),
    7: (-0.20682, -0.00045708, -0.20845, 0.0079487, -0.00089672, 0.071524, -0.027474),
    8: (-1.2356, 0.44858, -0.7992, 1.0931, -0.99829, 0.57899, -0.16044),
    9: (-0.88869, 0.15728, -0.22894, 0.33781, -0.26094, 0.10049, -0.015035),
    10: (3.0, -0.13751, 0.18471, -0.11275, 0.015832, 0.0078688, -0.0018982),
    11: (-3.4833, -0.037022, 0.00060129, 0.10919, -0.08617, 0.025294, -0.0027051),
    12: (-6.9812, -0.071191, 0.027165, -0.0079419, 0.00081333, 0.00018724, -5.0425e-05),
    13: (-4.6026, -0.053459, 0.019953, -0.0060165, 0.0010773, -0.00010674, 4.1649e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.073, None),  # 1
    (2.53, 0.329, 1.535),
    (1.985, 0.049, None),
    (1.269, 0.332, 1.544),
    (1.805, 0.172, None),  # 5
    (3.263, 0.688, 1.535),
    (-3.818, 0.183, None),
    (-0.87, 0.292, 1.64),
    (-1.883, 0.04, None),
    (-19.516, 0.622, 1.544),  # 10
    (-1.039, 0.053, None),
    (2.322, 0.639, 1.535),
    (0.9, 0.8, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.402, None),  # 15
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
