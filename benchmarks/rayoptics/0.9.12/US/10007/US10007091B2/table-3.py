"""Miniature camera lens, 6 elements, 4.488 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.88533, 0.013661, 0.006513, -0.00261, -0.00015, 0.002641, -0.0012),
    3: (12.97105, -0.03308, 0.019936, 0.024113, -0.05161, 0.039746, -0.01227),
    4: (31.42672, -0.09237, 0.105661, -0.04578, -0.0234, 0.040717, -0.0154),
    5: (-2.99452, -0.05007, 0.077926, -0.05807, 0.032998, -0.01632, 0.007215),
    6: (-2244.44, -0.03609, -0.04357, 0.021462, 0.031592, -0.05974, 0.025855),
    7: (-52.776, -0.05057, -0.04078, 0.005783, 0.005959, -0.00413, 0.000812),
    8: (6.85058, 0.03421, -0.10758, 0.075422, -0.03084, 0.008827, -0.00132),
    9: (0.0, -0.00608, -0.05152, 0.035071, -0.00896, -0.00014, 0.00038),
    10: (78.61808, -0.04853, 0.003439, -7.9e-06, 0.000121, -0.00074, 0.000234),
    11: (-0.68733, 0.04488, -0.01698, 0.011015, -0.00278, 0.00032, -1.6e-05),
    12: (0.0, -0.02691, 0.009054, -0.00051, -2.3e-05, 2.1e-06, 2.75e-08),
    13: (-11.5165, -0.03092, 0.006713, -0.00116, 0.000119, -7.1e-06, 1.9e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.310658, None),  # 1
    (2.141276, 0.517963, 1.666),
    (9.453879, 0.082276, None),
    (9.63595, 0.219644, 1.64),
    (4.098793, 0.386119, None),  # 5
    (-104.008867, 0.846604, 1.544),
    (-6.219849, 0.21005, None),
    (-3.933085, 0.299798, 1.64),
    (-7.91838, 0.174335, None),
    (-20.026908, 0.781276, 1.535),  # 10
    (-1.714473, 0.552967, None),
    (-3.49309, 0.534878, 1.535),
    (2.76138, 0.2, None),
    (0.0, 0.145, 1.517),
    (0.0, 0.729133, None),  # 15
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
