"""Miniature camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.085  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.038077, -0.00905, 0.000906, -3.5e-05),
    4: (0.0, 0.036319, 0.007743, -0.0113, 0.002216),
    5: (0.0, 0.001981, 0.007313, -0.00387, 0.000506),
    6: (0.0, 0.036503, 0.005721, 0.0, 0.0),
    8: (0.0, 0.020138, 0.000255, 0.0, 0.0),
    9: (0.0, 0.003421, -0.00013, -0.00081, 0.000216),
    10: (0.0, 0.001956, -0.00224, 0.000458, -8.1e-05),
    11: (0.0, -0.01927, 0.020429, -0.00499, 0.000478),
    12: (0.0, -0.00859, 0.014604, -0.0039, 0.000434),
    13: (0.0, 0.023554, -0.0051, 0.000495, -2.2e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.12, 0.622, 1.7725),  # 1
    (3.132, 1.253, None),
    (23.154, 0.694, 1.5311),
    (2.16, 0.698, None),
    (3.684, 2.8, 1.6612),  # 5
    (5.601, 0.319, None),
    (0.0, 0.177, None),
    (58.845, 2.091, 1.618),
    (-2.654, 0.1, None),
    (4.258, 2.631, 1.5348),  # 10
    (-2.417, 0.043, None),
    (-2.399, 1.368, 1.6328),
    (-8.176, 0.5, None),
    (0.0, 0.4, 1.5168),
    (0.0, 1.312, None),  # 15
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
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
