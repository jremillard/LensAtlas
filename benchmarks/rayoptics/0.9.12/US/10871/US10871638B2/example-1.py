"""Projection lens with an image inside, 21 elements, 1 mm, f/2.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-16.0, 0.00780565731, 0.00198877138, -0.000710431147, 6.00756069e-05, 7.11298668e-06, -1.53259138e-06, 1.00469312e-08, 1.67665173e-08, -1.09049559e-09, -5.72147771e-11, 9.30758233e-12, -1.92865588e-13, -3.42026736e-14, 2.25968239e-15),
    2: (-1.075483618, 0.0196365534, -0.020563305, 0.0215570486, -0.0154383962, 0.00764509316, -0.00269291901, 0.000687572818, -0.000128696119, 1.76771431e-05, -1.76132942e-06, 1.23807783e-07, -5.81694159e-09, 1.63835343e-10, -2.09037047e-12),
    11: (0.0, 0.0, -0.00294534426, 0.0, 0.000668498838, 0.0, -3.0646123e-05, 0.0, 2.32888251e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 0.0, 0.00292683074, 0.0, 0.000284021543, 0.0, 3.19906389e-05, 0.0, -9.73315724e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    24: (-15.999998, -0.00441653919, 0.00670548127, -0.00285767852, -9.50701994e-05, 3.47594047e-05, 4.85004926e-06, 2.98557925e-06, -5.16371652e-07, -3.60149713e-07, 1.2434422e-07, 2.77688827e-08, 2.11874068e-10, -1.13748773e-10, 6.52711664e-10),
    25: (-3.59178583, -0.00868217255, 0.0172160128, -0.0033164622, -0.00107846865, 0.0007051624, -0.000201532053, 5.96694256e-05, -9.65655992e-06, 1.58278701e-07, -5.74681109e-09, 8.22157837e-08, -1.99057331e-08, 1.86576428e-09, -1.14845188e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.9769, 0.6691, 1.53158),  # 1
    (15.4555, 1.3989, None),
    (11.7067, 0.4959, 1.58913),
    (5.2679, 1.0785, None),
    (8.1056, 0.3488, 1.8919),  # 5
    (3.9314, 1.4795, None),
    (29.9862, 0.2726, 1.72916),
    (3.2426, 0.713, None),
    (3.6171, 0.3932, 1.8061),
    (4.3293, 0.07, None),  # 10
    (4.7549, 0.2676, 1.58313),
    (3.5452, 1.3453, None),
    (0.0, 4.0143, 1.5168),
    (0.0, 0.9367, None),
    (7.0465, 1.6057, 1.5927),  # 15
    (-443.5068, 0.6654, None),
    (10.5833, 2.4724, 1.497),
    (-3.8937, 0.004, None),
    (-3.9313, 0.2169, 1.72047),
    (-7.1186, 1.2603, None),  # 20
    (6.7412, 2.1094, 1.497),
    (-4.3366, 0.2309, 1.84666),
    (-15.2333, 3.643, None),
    (-5.9692, 0.6691, 1.58573),
    (-3.2492, 9.251, None),  # 25
    (-16.6644, 1.3956, 1.8061),
    (-8.147, 13.8338, None),
    (25.9261, 0.4271, 1.717),
    (20.496, 1.476, None),
    (6491.1739, 1.1655, 1.56883),  # 30
    (-15.5033, 11.8249, None),
    (8.0376, 0.9065, 1.59522),
    (64.3351, 4.8015, None),
    (9.1564, 0.1781, 1.56732),
    (3.9216, 2.5254, None),  # 35
    (-3.4904, 0.1915, 1.85478),
    (15.9643, 0.0041, None),
    (16.377, 0.8955, 1.497),
    (-5.022, 0.0039, None),
    (55.2215, 1.7472, 1.497),  # 40
    (-4.8826, 3.3856, None),
    (27.0478, 0.9444, 1.92286),
    (-18.7175, 3.0777, None),
    (0.0, 11.7754, 1.51633),
    (0.0, 0.0, None),  # 45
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
