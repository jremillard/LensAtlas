"""Miniature camera lens, 6 elements, 4.18 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (1.0044, -0.038986, 0.041929, -0.21194, 0.25837, -0.16567, -0.0059039, 0.0),
    3: (-15.655, -0.14008, 0.035532, 0.21361, -0.45667, 0.32434, -0.086034, 0.0),
    4: (-20.0, -0.15715, 0.1808, 0.20588, -0.65629, 0.65102, -0.21046, 0.0),
    5: (-6.3765, -0.023945, 0.11607, 0.20905, -0.67862, 0.76313, -0.25157, 0.0),
    6: (-7.6774, -0.16281, -0.31034, 0.86831, -1.9825, 2.0514, -0.70658, 0.015015),
    7: (-20.0, -0.098686, -0.212, 0.5806, -1.0297, 0.93308, -0.34824, 0.039843),
    8: (-4.93, -0.15188, 0.20527, -0.079702, 0.018006, -0.007314, 0.00030253, 0.0),
    9: (-1.3143, -0.033776, 0.19571, -0.37993, 0.44027, -0.25228, 0.068179, -0.0070829),
    10: (-1.1064, 0.016513, -0.056054, 0.01996, -0.0025251, 9.0069e-05, -1.5435e-08, 0.0),
    11: (-15.351, -0.052301, -0.040085, 0.027397, -0.0086811, 0.0024376, -0.00045388, 3.3211e-05),
    12: (-56.674, -0.072869, -0.03106, 0.030432, -0.0083777, 0.00104, -5.239e-05, 3.3105e-07),
    13: (-10.483, -0.05818, 0.014031, -0.0016592, -0.00030301, 0.00013317, -1.7384e-05, 8.0751e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.298, None),  # 1
    (1.567, 0.559, 1.544),
    (3.965, 0.036, None),
    (6.79, 0.233, 1.65),
    (5.719, 0.503, None),  # 5
    (-93.0, 0.24, 1.614),
    (-155.0, 0.311, None),
    (-1.366, 0.62, 1.544),
    (-0.942, 0.088, None),
    (-6.312, 0.32, 1.634),  # 10
    (177.0, 0.051, None),
    (2.064, 0.589, 1.535),
    (1.188, 0.6, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.835, None),  # 15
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
