"""Miniature camera lens, 6 elements, 4.225 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.49179, -0.016161767, 0.008352796, -0.011228986, 0.013295837, -0.009884305, 0.003189658, -0.000259957),
    2: (0.38729, -0.031264038, 0.00091055, 0.008581547, -0.001928465, -0.013382933, 0.008239422, -0.001328269),
    3: (-6.4815, -0.000425687, -0.041939526, 0.004199017, 0.036045525, -0.073128067, 0.033059949, -0.002392712),
    4: (11.686, -0.053075515, -0.034378032, -0.037895937, 0.059033592, -0.067481402, 0.027860904, -0.00110033),
    5: (-2.279e+18, -0.083757648, -0.039771998, -0.063766996, -0.008467134, 0.027866051, 0.003755607, -0.002082867),
    6: (-703590000.0, -0.050100415, 0.038693097, -0.14078822, 0.15304992, -0.087036869, 0.020964858, -0.000111172),
    7: (3.1668, -0.044641733, 0.054301621, 0.07676728, -0.056355753, -0.01200729, 0.020621781, -0.004431186),
    8: (-0.3134, 0.008464767, -0.035728038, 0.061641093, -0.036663688, 0.018202611, -0.002912174, -6.41824e-05),
    9: (-9.9987, 0.021710569, -0.20382079, 0.36118867, -0.43053065, 0.30206248, -0.11165298, 0.016685763),
    10: (5.9116, -0.16646409, 0.23615172, -0.25725607, 0.17144767, -0.063705826, 0.0124, -0.00099),
    11: (-11.795, -0.16646409, 0.031287796, -0.002303106, -0.00027483, 1.44e-05, 7.7e-06, -7.14e-07),
    12: (-3.2878, -0.10539554, 0.016438127, -0.002984639, 0.000318358, -1.76e-05, 4.11e-07, -3.53e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.871, 0.355, 1.7435),  # 1
    (2.262, 0.197, None),
    (2.504, 0.44, 1.514),
    (5.446, 0.34, None),
    (-1932.884, 0.259, 1.6056),  # 5
    (-373.187, 0.2, None),
    (-2.836, 0.55, 1.53),
    (-1.495, 0.048, None),
    (-1.916, 0.25, 1.614),
    (-9.511, 0.204, None),  # 10
    (1.616, 1.229, 1.4874),
    (1.852, 0.621, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.601, None),  # 14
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
