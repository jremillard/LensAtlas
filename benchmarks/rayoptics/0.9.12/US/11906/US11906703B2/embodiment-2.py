"""US11906703B2/embodiment-2: miniature camera lens, 9 elements, 6.734 mm, f/2.42. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.734 / 2.42
HALF_FIELD = 41.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.768, None),  # 1: stop
    (2.938, 0.69, (1.5444, 56.43)),
    (3.597, 0.072, None),
    (3.826, 0.527, (1.5444, 56.43)),
    (15.826, 0.05, None),  # 5
    (5.516, 0.3, (1.68, 18.4)),
    (3.752, 0.755, None),
    (26.023, 0.441, (1.5444, 56.43)),
    (20.971, 0.257, None),
    (29.823, 0.406, (1.5444, 56.43)),  # 10
    (-8.973, 0.144, None),
    (-5.378, 0.435, (1.6032, 28.29)),
    (-11.813, 0.108, None),
    (-10.775, 0.4, (1.645, 22.5)),
    (-20.111, 0.273, None),  # 15
    (3.481, 0.654, (1.5444, 56.43)),
    (71.789, 1.435, None),
    (-8.396, 0.65, (1.5444, 56.43)),
    (4.034, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.192, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.045637, -7.2306e-04, 1.2164e-04, 8.0561e-05, -2.1209e-05, 5.6373e-07, 0.0, 0.0, 0.0, 0.0),
    3: (-5.5426, 1.3758e-03, -5.8475e-03, 6.2512e-04, 4.6327e-04, -1.6616e-04, 3.0563e-05, -2.5558e-06, 0.0, 0.0),
    4: (-8.8228, 1.006e-02, -9.3618e-03, 1.6472e-03, 3.2713e-04, -1.0845e-04, 1.1386e-05, 0.0, 0.0, 0.0),
    5: (-9.6935, -4.3772e-03, 6.5447e-03, -3.3828e-03, 1.124e-03, -2.224e-04, 2.0976e-05, 4.5999e-07, 0.0, 0.0),
    6: (-2.1504, -2.3487e-02, 1.1081e-02, -3.6954e-03, 3.9633e-04, 8.0179e-05, -1.5525e-05, 0.0, 0.0, 0.0),
    7: (1.5685, -2.2683e-02, 5.4546e-03, -1.0142e-03, -2.7017e-04, 1.8773e-04, -2.0143e-05, 0.0, 0.0, 0.0),
    8: (-7.829, -1.6196e-02, 4.6829e-03, -5.2618e-03, 2.5032e-03, -7.9999e-04, 1.2933e-04, -5.697e-06, 0.0, 0.0),
    9: (-7.6834, -3.0446e-02, 1.5669e-02, -1.3454e-02, 6.5101e-03, -1.9409e-03, 2.9166e-04, -1.5428e-05, 0.0, 0.0),
    10: (-0.53955, -3.1904e-02, -3.9208e-03, 1.1528e-02, -1.4159e-02, 7.9842e-03, -2.3526e-03, 3.5265e-04, -2.1027e-05, 0.0),
    11: (3.1739, 1.2991e-02, -4.5249e-02, 2.846e-02, -1.4171e-02, 5.3884e-03, -1.2547e-03, 1.5356e-04, -7.5242e-06, 0.0),
    12: (0.096711, 3.3562e-02, -6.0966e-02, 3.8267e-02, -1.2817e-02, 2.6859e-03, -3.6454e-04, 3.1161e-05, -1.5218e-06, 3.1783e-08),
    13: (7.029, 2.9551e-03, -3.9419e-02, 3.2574e-02, -1.3834e-02, 3.4402e-03, -5.1114e-04, 4.4557e-05, -2.0997e-06, 4.113e-08),
    14: (7.0182, 7.6276e-03, -2.5474e-03, 3.0251e-03, -2.6625e-03, 1.022e-03, -2.1044e-04, 2.4547e-05, -1.5284e-06, 3.9383e-08),
    15: (4.1506, -1.4579e-02, 1.5783e-02, -8.3784e-03, 2.3513e-03, -3.9615e-04, 4.1758e-05, -2.6996e-06, 9.7876e-08, -1.5237e-09),
    16: (-0.66756, -1.2992e-02, -1.5754e-04, 2.2145e-04, -3.1795e-05, 4.7796e-07, 2.0915e-07, -1.7438e-08, 5.5423e-10, -6.4792e-12),
    17: (-10.0, 2.2709e-02, -9.7015e-03, 2.3181e-03, -3.4055e-04, 3.0774e-05, -1.7121e-06, 5.7042e-08, -1.0408e-09, 7.9646e-12),
    18: (-6.3812, -2.8529e-02, 2.9452e-03, 6.4639e-05, -3.0758e-05, 2.604e-06, -1.1897e-07, 3.2723e-09, -5.1468e-11, 3.5674e-13),
    19: (-0.86692, -3.1637e-02, 4.8856e-03, -5.8242e-04, 5.1464e-05, -3.2303e-06, 1.3583e-07, -3.6123e-09, 5.502e-11, -3.6615e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
