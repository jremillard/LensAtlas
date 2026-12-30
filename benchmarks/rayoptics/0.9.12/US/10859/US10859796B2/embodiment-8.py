"""Miniature camera lens, 6 elements, 3.91 mm, f/1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.6184, 0.061837, -0.00029733, -0.030053, 0.055907, -0.059103, 0.030432, -0.0067809),
    2: (-46.6299, -0.12415, 0.1779, -0.14983, 0.10919, -0.12135, 0.089936, -0.02645),
    3: (-21.7354, -0.17685, 0.35182, -0.20997, 0.066223, -0.11206, 0.16445, -0.070782),
    4: (-15.3635, 0.018047, 0.17774, -0.10651, 0.15061, -0.32325, 0.40698, -0.15425),
    5: (-5.3437, -0.12481, -0.019806, 0.060802, -0.13055, 0.2063, -0.22318, 0.12821),
    6: (-69.8175, -0.085553, -0.024181, -0.032193, 0.03659, -0.001987, -0.015447, 0.0098993),
    7: (-41.1804, 0.034535, -0.013846, -0.0047239, -0.072329, 0.086801, -0.043572, 0.0084484),
    8: (-8.7265, -0.055323, 0.10516, -0.14195, 0.10406, -0.03962, 0.0068561, -0.00037311),
    9: (-25.3335, 0.084168, -0.1518, -0.025127, 0.092761, -0.046599, 0.0099491, -0.00080889),
    10: (-4.752, 0.19624, -0.34144, 0.20476, -0.066321, 0.012664, -0.0013195, 5.5601e-05),
    11: (-43.8503, -0.18011, 0.014125, 0.044682, -0.021922, 0.0045761, -0.00045554, 1.7374e-05),
    12: (-6.6358, -0.17873, 0.10995, -0.042208, 0.0099545, -0.0014527, 0.0001212, -4.3871e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6885, 0.8188, 1.62),  # 1
    (5.5388, 0.0687, None),
    (4.6702, 0.24, 1.67),
    (2.8039, 0.3997, None),
    (18.2932, 0.4687, 1.55),  # 5
    (15.0388, 0.3468, None),
    (-12.0349, 0.5545, 1.55),
    (-1.6349, 0.03, None),
    (-14.3403, 0.3521, 1.65),
    (-9.9998, 0.0827, None),  # 10
    (7.182, 0.33, 1.54),
    (1.2409, 0.5107, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3371, None),  # 14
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
