"""US12554099B2/embodiment-4: miniature camera lens, 11 elements, 8.44 mm, f/1.86. RayOptics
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
STOP = 3
EPD = 8.44 / 1.86
HALF_FIELD = 43.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.764, 0.637, (1.544, 55.9)),  # 1
    (5.086, 0.578, None),
    (0.0, -0.484, None),  # 3: stop
    (5.713, 0.526, (1.544, 55.9)),
    (18.095, 0.058, None),  # 5
    (13.89, 0.439, (1.544, 55.9)),
    (39.098, 0.03, None),
    (17.671, 0.3, (1.634, 23.8)),
    (7.466, 0.725, None),
    (67.809, 0.32, (1.666, 16.4)),  # 10
    (23.595, 0.061, None),
    (-148.73, 0.833, (1.544, 55.9)),
    (-12.013, 0.085, None),
    (-9.875, 0.365, (1.584, 28.2)),
    (-18.596, -0.27, None),  # 15
    (0.0, 0.511, None),
    (19.524, 0.434, (1.584, 28.2)),
    (58.435, 0.619, None),
    (38.006, 0.449, (1.559, 40.4)),
    (28.976, 0.374, None),  # 20
    (3.403, 0.581, (1.544, 55.9)),
    (6.817, 1.611, None),
    (-12.762, 0.5, (1.544, 55.9)),
    (5.397, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),  # 25
    (0.0, 0.503, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (0.0, -2.3403e-04, -8.2006e-05, -4.2742e-06, 2.9004e-06, -1.039e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 7.826e-04, -1.2161e-03, 4.4173e-04, -2.3645e-05, -3.6085e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.19334, 1.2994e-03, -8.8266e-04, 2.4285e-04, 1.062e-04, -4.0705e-05, 5.5797e-06, -3.2518e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (27.774, -7.2001e-05, -1.2796e-03, 6.8459e-04, -1.2773e-04, 1.0078e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.1894e-03, -1.3331e-03, 6.5476e-04, -1.1016e-04, 9.1592e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (62.754, -5.0157e-03, 2.3169e-04, 6.8437e-04, -2.7669e-04, 4.4859e-05, -8.3249e-07, -2.9303e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (18.418, -4.863e-03, 6.2661e-04, 9.9041e-04, -5.7375e-04, 1.4098e-04, -1.54e-05, 5.9917e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (2.3718, -2.3808e-03, 6.4064e-05, 2.3207e-04, -1.4823e-04, 3.2266e-05, -2.1873e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (99.0, -9.6343e-03, -2.0432e-03, 1.0948e-04, 5.9554e-06, -3.5266e-06, 3.5707e-06, -5.1164e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-6.0558, -1.0441e-03, -7.4424e-03, 3.9909e-03, -1.4427e-03, 3.2097e-04, -3.7383e-05, 1.8635e-06, -1.5962e-08, 0.0, 0.0, 0.0, 0.0),
    12: (56.707, 4.0963e-03, -7.7983e-03, 5.7878e-03, -2.3353e-03, 5.6259e-04, -8.108e-05, 6.4297e-06, -2.1611e-07, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 1.8863e-03, -4.9019e-03, 1.7983e-03, 7.7554e-05, -2.1695e-04, 6.4055e-05, -8.9746e-06, 6.3466e-07, -1.837e-08, 0.0, 0.0, 0.0),
    14: (-6.6677, 7.4401e-03, -9.9853e-04, -3.6003e-03, 2.6446e-03, -9.3932e-04, 1.9099e-04, -2.2392e-05, 1.4089e-06, -3.6991e-08, 0.0, 0.0, 0.0),
    15: (0.0, 3.0928e-03, 3.4005e-03, -5.3116e-03, 2.6703e-03, -8.0873e-04, 1.6165e-04, -2.2143e-05, 2.1412e-06, -1.482e-07, 7.1139e-09, -2.0864e-10, 2.6795e-12),
    17: (-4.9987, 1.1608e-03, -3.6958e-03, 5.0312e-04, 1.1769e-04, -6.1569e-05, 1.1184e-05, -1.0645e-06, 5.3763e-08, -1.1452e-09, 0.0, 0.0, 0.0),
    18: (-1.0, 7.4694e-03, -9.0251e-03, 2.7619e-03, -5.3558e-04, 7.4732e-05, -7.6457e-06, 5.3159e-07, -2.139e-08, 3.6376e-10, 0.0, 0.0, 0.0),
    19: (0.0, 1.9768e-02, -5.7647e-03, 6.4865e-04, -2.995e-05, -5.874e-06, 1.9184e-06, -2.9548e-07, 2.7633e-08, -1.557e-09, 4.6409e-11, -3.9427e-13, -7.45e-15),
    20: (1.1727, -3.8063e-03, 3.0599e-03, -1.3409e-03, 2.6533e-04, -3.1422e-05, 2.3256e-06, -1.0363e-07, 2.5182e-09, -2.5463e-11, 0.0, 0.0, 0.0),
    21: (-1.6339, -9.5872e-03, 9.4222e-04, -7.9317e-04, 1.9973e-04, -2.4987e-05, 1.7534e-06, -7.0241e-08, 1.5082e-09, -1.3533e-11, 0.0, 0.0, 0.0),
    22: (-9.8122, 1.4678e-02, -5.4866e-03, 5.8055e-04, -1.0207e-05, -3.4034e-06, 3.4731e-07, -1.5147e-08, 3.2251e-10, -2.7351e-12, 0.0, 0.0, 0.0),
    23: (0.02996, -1.4791e-02, -2.971e-05, 1.4164e-04, -1.0622e-05, 3.336e-07, -3.4572e-09, -6.3725e-11, 2.0095e-12, -1.5189e-14, 0.0, 0.0, 0.0),
    24: (-1.6009, -1.6314e-02, 1.2091e-03, -5.3043e-05, 1.8051e-06, -9.707e-08, 5.3852e-09, -1.7638e-10, 2.9182e-12, -1.9024e-14, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 17,
    9: 19,
    10: 21,
    11: 23,
}  # number: front surface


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
