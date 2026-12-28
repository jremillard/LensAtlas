"""US12730283B2/embodiment-4: miniature camera lens, 7 elements, 8.446 mm, f/1.75. RayOptics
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
EPD = 8.446 / 1.75
HALF_FIELD = 42.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.044, None),  # 1: stop
    (3.602, 1.06, (1.4959, 81.65)),
    (12.648, 0.33, None),
    (10.027, 0.289, (1.67, 19.39)),
    (8.612, 0.78, None),  # 5
    (-31.576, 0.329, (1.67, 19.39)),
    (108.253, 0.034, None),
    (36.424, 0.78, (1.5444, 55.82)),
    (-16.465, 0.868, None),
    (38.812, 1.28, (1.5661, 37.71)),  # 10
    (12.384, 0.33, None),
    (5.221, 0.687, (1.5444, 55.82)),
    (-62.804, 1.14, None),
    (11.652, 0.559, (1.5346, 55.69)),
    (2.5, 0.35, None),  # 15
    (0.0, 0.31, (1.5168, 64.17)),
    (0.0, 1.075, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.029751, -1.8162e-04, 3.9821e-06, 4.3797e-05, -5.9021e-05, 3.0971e-05, -8.6412e-06, 1.2208e-06, -6.8808e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (8.4472, -2.3625e-03, -2.1773e-04, 5.7878e-04, -5.0732e-04, 2.6861e-04, -8.7011e-05, 1.6842e-05, -1.7652e-06, 7.5814e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.91118, -5.1956e-03, 1.0766e-03, -2.2154e-04, 1.9645e-04, -6.3799e-05, 9.4276e-06, 1.813e-07, -1.566e-07, 8.311e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-2.5965, -3.3346e-03, 8.305e-04, -2.8702e-04, 3.1923e-04, -1.7272e-04, 6.0565e-05, -1.3462e-05, 1.7896e-06, -1.0403e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.6261, -7.0416e-03, -6.5878e-03, 3.1112e-03, -1.4226e-03, 4.7101e-04, -1.0269e-04, 1.3437e-05, -7.6623e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1839.1, -8.1902e-04, -8.4248e-03, 1.3547e-03, 1.0948e-03, -7.5904e-04, 2.2707e-04, -3.7701e-05, 3.4344e-06, -1.3551e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (198.98, -1.5677e-03, -2.4286e-03, -1.4325e-03, 2.2264e-03, -1.058e-03, 2.6829e-04, -3.9298e-05, 3.1466e-06, -1.067e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-19.652, -1.2642e-02, 6.5632e-05, 1.4317e-03, -1.1323e-03, 4.8364e-04, -1.235e-04, 1.8798e-05, -1.5888e-06, 5.7893e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (61.046, -9.9527e-03, -5.7881e-03, 1.0328e-02, -1.1999e-02, 9.9354e-03, -5.9122e-03, 2.5338e-03, -7.8475e-04, 1.7544e-04, -2.8012e-05, 3.1133e-06, -2.2877e-07, 9.9897e-09, -1.9631e-10),
    11: (6.304, -1.2247e-03, -1.9723e-02, 1.2594e-02, -4.9164e-03, 1.339e-03, -2.6386e-04, 3.8032e-05, -3.9966e-06, 3.0179e-07, -1.5909e-08, 5.5468e-10, -1.148e-11, 1.0669e-13, 0.0),
    12: (-1.0373, 3.2138e-02, -2.569e-02, 1.0591e-02, -3.1261e-03, 6.4553e-04, -9.121e-05, 8.3283e-06, -3.9931e-07, -4.5362e-09, 2.1268e-09, -1.5176e-10, 5.5664e-12, -1.0805e-13, 8.7643e-16),
    13: (167.52, 4.0683e-02, -1.4192e-02, 3.0987e-03, -5.2222e-04, 5.8994e-05, -2.3201e-06, -5.2435e-07, 1.1562e-07, -1.1916e-08, 7.603e-10, -3.1436e-11, 8.2326e-13, -1.2455e-14, 8.3133e-17),
    14: (-0.57838, -4.4217e-02, 4.1429e-03, 6.0721e-04, -3.1939e-04, 6.4321e-05, -7.8478e-06, 6.4019e-07, -3.6433e-08, 1.4722e-09, -4.2206e-11, 8.4111e-13, -1.1099e-14, 8.7303e-17, -3.1019e-19),
    15: (-1.0019, -5.8363e-02, 1.2193e-02, -2.0624e-03, 2.6842e-04, -2.6408e-05, 1.9513e-06, -1.0768e-07, 4.4014e-09, -1.3155e-10, 2.815e-12, -4.1625e-14, 3.997e-16, -2.2086e-18, 5.1946e-21),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
