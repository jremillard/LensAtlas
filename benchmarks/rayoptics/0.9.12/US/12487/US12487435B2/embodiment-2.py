"""Wide-angle lens, 5 elements, 3 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.82076, 0.026084, 1.9388, -19.227, 132.14, -653.46, 2220.8, -4807.0, 5797.8, -2959.5),
    3: (-95.608, 0.36235, -4.8791, 43.276, -290.22, 1229.9, -3189.2, 4816.6, -3845.4, 1316.5),
    4: (100.04, -0.054675, 1.7821, -22.844, 205.56, -1192.9, 4529.6, -10725.0, 14262.0, -7997.4),
    5: (35.607, 0.060494, 4.85, -62.069, 506.23, -2387.6, 6386.3, -8359.4, 2220.4, 3579.0),
    6: (35.457, -0.16673, -2.3091, 29.439, -200.19, 689.82, -552.44, -3753.1, 11736.0, -10577.0),
    7: (6.888, -0.2396, 0.038865, -0.64364, 6.187, -22.56, 46.095, -49.61, 23.182, -2.7019),
    8: (0.90068, -0.14428, 0.0027951, 0.047068, 0.24178, -0.32285, 0.15835, -0.037077, 0.0051293, -0.00055886),
    9: (-2.688, -0.042948, -0.20548, 0.51707, -0.42332, 0.2083, -0.11181, 0.057917, -0.017005, 0.0019503),
    10: (-10.994, -0.20517, 0.19702, -0.064885, -0.011911, 0.019052, -0.0077133, 0.0016209, -0.00018026, 8.4122e-06),
    11: (-28.092, -0.079596, -0.0029179, 0.051111, -0.053516, 0.028983, -0.0092631, 0.0017434, -0.00017768, 7.5381e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2, None),  # 1
    (0.943, 0.362, 1.545),
    (2.991, 0.038, None),
    (66.002, 0.2, 1.671),
    (7.097, 0.267, None),  # 5
    (-3.615, 0.206, 1.661),
    (-4.729, 0.299, None),
    (-2.809, 0.614, 1.545),
    (-0.832, 0.296, None),
    (-1.418, 0.268, 1.545),  # 10
    (2.119, 0.424, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.3, None),  # 13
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
