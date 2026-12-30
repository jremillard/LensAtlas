"""Wide-angle lens, 7 elements, 4.48 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-99.0, 0.012018, 0.0017075, -0.001207, 0.00040985, -6.8162e-05, 0.0, 0.0, 0.0, 0.0),
    2: (-76.7481, 0.027146, -0.0037195, 0.0020881, -0.00037556, -1.7825e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-0.4778, 0.0041928, -0.01487, 0.027543, -0.039373, 0.032963, -0.015067, 0.0029121, 0.0, 0.0),
    4: (-52.4486, 0.026439, -0.060522, 0.061124, -0.050284, 0.028436, -0.0099517, 0.0021561, 0.0, 0.0),
    6: (-21.4033, -0.026441, -0.01538, 0.01346, -0.026562, 0.033868, -0.026991, 0.012222, -0.0023016, 0.0),
    7: (11.464, -0.030398, -0.0088967, 9.5403e-05, 0.0040424, -0.0063175, 0.0061495, -0.0030576, 0.00058465, 0.0),
    8: (2.6488, -0.08261, 0.11117, -0.33893, 0.62269, -0.73336, 0.56055, -0.26644, 0.070981, -0.008027),
    9: (9.5003, -0.090908, 0.15368, -0.23694, 0.23441, -0.15195, 0.064503, -0.017269, 0.0026337, -0.00017194),
    10: (19.0239, -0.10844, 0.22209, -0.23387, 0.15511, -0.068038, 0.019685, -0.003616, 0.00038077, -1.7349e-05),
    11: (-2.2466, -0.024314, 0.055645, -0.056929, 0.031578, -0.010226, 0.0019715, -0.00021614, 1.155e-05, -1.8049e-07),
    12: (-83.0612, 0.10004, -0.066054, 0.018418, -0.0023322, -6.6646e-05, 5.6276e-05, -6.0516e-06, 2.0997e-07, 4.7334e-10),
    13: (0.407, 0.078622, -0.062561, 0.02175, -0.0047893, 0.00070171, -6.841e-05, 4.28e-06, -1.5555e-07, 2.4911e-09),
    14: (-6.9149, -0.042571, -0.021337, 0.011833, -0.0025153, 0.00030251, -2.2266e-05, 9.9713e-07, -2.5045e-08, 2.7139e-10),
    15: (-3.5656, -0.050312, 0.0061758, 0.00026071, -0.00016896, 2.3094e-05, -1.6994e-06, 7.2965e-08, -1.7153e-09, 1.7031e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (778.893, 0.3952, 1.65),  # 1
    (-49.8871, 0.0503, None),
    (2.7089, 0.5137, 1.55),
    (4.8107, 0.1235, None),
    (0.0, 0.238, None),  # 5
    (25.4197, 0.6156, 1.55),
    (-5.0825, 0.4187, None),
    (-3.1844, 0.4608, 1.68),
    (-8.1501, 0.324, None),
    (-9.5154, 0.8627, 1.55),  # 10
    (-1.963, 0.0499, None),
    (13.9206, 0.6252, 1.67),
    (6.5284, 0.413, None),
    (1.6149, 0.5079, 1.53),
    (1.03, 0.8126, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3855, None),  # 17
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
