"""Miniature camera lens, 4 elements, 3.6 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-8.88423, 0.2345, -0.158644, -0.0861042, 0.395937, -0.182584, -0.35622, 0.268386),
    2: (-1.0, -0.0239612, 0.134833, -0.561738, 1.77392, -3.12783, 1.91363, 0.240924),
    4: (-1.17781, -0.126095, 0.180874, 0.295093, -2.06698, 4.2039, -4.26889, 1.72244),
    5: (-6.11416, 0.0664457, 0.0974938, 0.0911145, -0.731622, 1.50537, -1.38102, 0.401925),
    6: (0.999457, -0.133159, 0.0833445, -0.192901, 0.305608, -0.500057, 0.608376, -0.247089),
    7: (-0.138091, -0.214916, 0.266691, -0.486813, 0.523144, -0.303085, 0.0492746, 0.0184033),
    8: (-1.70597, -0.309771, 0.124288, -0.052789, 0.0161661, -0.00230225, 8.77015e-05, 0.0),
    9: (-3.53932, -0.144358, 0.0645418, -0.0232298, 0.00488684, -0.000554207, 2.63641e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.63406, 0.473, 1.544),  # 1
    (-83.2751, 0.025, None),
    (0.0, 0.069, None),
    (3.872, 0.22, 1.634),
    (1.63878, 0.516, None),  # 5
    (-7.5568, 0.605, 1.544),
    (-2.42649, 0.823, None),
    (1.72216, 0.638, 1.583),
    (1.13961, 0.5, None),
    (0.0, 0.3, 1.516),  # 10
    (0.0, 0.304, None),  # 11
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
