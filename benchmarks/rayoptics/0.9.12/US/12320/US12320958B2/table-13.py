"""Wide-angle lens, 6 elements, 3.22 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (0.0422, -0.029794, 0.85018, -8.9034, 57.097, -225.32, 554.7, -827.3, 683.23, -239.22, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (6.1452, -0.072763, -0.27176, 2.0714, -11.008, 34.017, -47.735, -18.806, 142.02, -125.26, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (90.0, -0.1387, 0.45404, -4.4241, 25.308, -82.207, 167.39, -232.73, 232.33, -130.67, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (68.9614, -0.083001, 0.71655, -3.5765, -2.9652, 104.66, -458.42, 949.74, -971.31, 389.63, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-29.4948, -0.25066, 1.5819, -13.271, 60.669, -176.93, 331.46, -392.35, 284.87, -104.18, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-46.8137, -0.017581, 0.1091, -0.78359, 0.13225, 8.0986, -29.486, 51.989, -47.262, 17.499, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-90.0, -0.28382, 3.0056, -35.286, 277.35, -1461.1, 5274.2, -13209.0, 22897.0, -26925.0, 20479.0, -9082.9, 1783.1, 0.0, 0.0),
    8: (-0.5536, -0.10976, -1.5175, 17.333, -115.76, 501.7, -1473.7, 2989.2, -4189.5, 3982.2, -2448.9, 878.54, -139.53, 0.0, 0.0),
    9: (66.5101, -0.28158, 0.69332, -4.4843, 20.673, -69.566, 171.94, -309.83, 404.02, -377.22, 247.37, -110.01, 31.125, -4.934, 0.31854),
    10: (1.1093, -0.43085, 1.2287, -3.6158, 8.1927, -13.593, 16.963, -16.163, 11.849, -6.6843, 2.8608, -0.89707, 0.19318, -0.025328, 0.0015133),
    11: (-12.7371, -0.95828, 1.188, -0.96461, 0.62068, -0.33738, 0.15351, -0.055715, 0.015424, -0.0031594, 0.00046667, -4.8081e-05, 3.2674e-06, -1.3121e-07, 2.3505e-09),
    12: (-4.3854, -0.48285, 0.69627, -0.69948, 0.50948, -0.27222, 0.10732, -0.031345, 0.0067833, -0.0010814, 0.00012513, -1.0205e-05, 5.5542e-07, -1.8075e-08, 2.6552e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3237, 0.3913, 1.54),  # 1
    (2.7791, 0.1457, None),
    (-23.5183, 0.1806, 1.67),
    (-9.5392, 0.019, None),
    (7.4405, 0.21, 1.67),  # 5
    (3.0892, 0.1441, None),
    (60.0, 0.4505, 1.54),
    (-3.2843, 0.4663, None),
    (-11.8409, 0.3947, 1.6),
    (-3.2393, 0.3703, None),  # 10
    (1.4248, 0.346, 1.53),
    (0.7129, 0.3651, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4065, None),  # 14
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
