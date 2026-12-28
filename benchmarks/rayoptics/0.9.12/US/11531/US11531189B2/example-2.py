"""US11531189B2/example-2: wide-angle lens, 8 elements, 4.28 mm, f/2.35. RayOptics 0.9.12.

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
EPD = 4.28 / 2.35
HALF_FIELD = 49.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1224, None),  # 1: stop
    (2.9136, 0.2862, (1.55, 56.11)),
    (4.6783, 0.0847, None),
    (2.8521, 0.2, (1.67, 20.4)),
    (2.2787, 0.1957, None),  # 5
    (62.3749, 0.5678, (1.76, 45.6)),
    (-2.0652, 0.025, None),
    (5.4825, 0.2, (1.67, 20.4)),
    (2.5996, 0.8076, None),
    (-2.0074, 0.2012, (1.55, 56.11)),  # 10
    (-2.7278, 0.2039, None),
    (-1.3116, 0.416, (1.55, 56.11)),
    (-1.1842, 0.025, None),
    (4.5, 0.7088, (1.64, 25.92)),
    (4.16, 0.7305, None),  # 15
    (-8.934, 0.4133, (1.55, 23.84)),
    (6.4995, 0.5494, None),
    (0.0, 0.11, (1.52, 64.17)),
    (0.0, 0.148, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.9329, -4.8356e-02, 1.1923e-01, -9.8362e-01, 3.973e+00, -9.8005e+00, 1.4966e+01, -1.3787e+01, 7.0109e+00, -1.5093e+00),
    3: (-18.9235, -6.0044e-03, -1.5757e-01, 1.1431e+00, -5.022e+00, 1.36e+01, -2.2671e+01, 2.2589e+01, -1.2208e+01, 2.7076e+00),
    4: (-2.4352, -1.0194e-01, -2.4478e-02, -1.2806e-02, 2.5321e-01, -1.5442e+00, 4.4329e+00, -6.8738e+00, 5.5168e+00, -1.8169e+00),
    5: (0.8909, -9.3747e-02, -6.552e-02, 3.455e-01, -1.3946e+00, 3.32e+00, -4.8663e+00, 4.2837e+00, -2.0842e+00, 4.2728e-01),
    6: (99.0, -1.8637e-02, 6.853e-03, -5.2022e-02, 1.0758e-01, -1.1761e-02, -3.2157e-01, 5.5411e-01, -3.7773e-01, 9.436e-02),
    7: (-0.1734, -2.1517e-02, 1.0701e-01, -4.3324e-01, 8.6527e-01, -1.1936e+00, 1.1882e+00, -8.0331e-01, 3.2304e-01, -5.6367e-02),
    8: (14.4381, -1.8014e-01, 4.1706e-01, -1.0009e+00, 1.5932e+00, -1.7437e+00, 1.2994e+00, -6.1931e-01, 1.6845e-01, -1.9887e-02),
    9: (-0.4625, -1.8791e-01, 2.9822e-01, -4.7492e-01, 5.2741e-01, -3.9732e-01, 1.9549e-01, -5.4651e-02, 6.1238e-03, 1.6063e-04),
    10: (0.1891, -2.3179e-01, 3.7923e-01, -6.718e-01, 1.1037e+00, -1.1378e+00, 7.4906e-01, -3.2165e-01, 8.3403e-02, -9.8549e-03),
    11: (-0.2409, -2.0423e-01, 3.5864e-01, -4.8025e-01, 4.3436e-01, -1.9908e-01, 2.9226e-02, 9.292e-03, -4.043e-03, 4.304e-04),
    12: (-1.0283, 1.8755e-01, -3.3059e-02, -1.3946e-01, 2.0175e-01, -1.3997e-01, 5.7196e-02, -1.3812e-02, 1.7613e-03, -8.5752e-05),
    13: (-1.1097, 1.3394e-01, -1.2258e-01, 1.0545e-01, -3.412e-02, -9.2751e-03, 1.1335e-02, -3.8554e-03, 6.0125e-04, -3.6489e-05),
    14: (0.5715, -7.6605e-02, -1.9902e-02, 5.0229e-02, -3.3279e-02, 1.2516e-02, -2.9804e-03, 4.4591e-04, -3.8252e-05, 1.4298e-06),
    15: (-58.5492, -6.6128e-03, -1.8769e-02, 1.5167e-02, -5.7075e-03, 1.2666e-03, -1.7691e-04, 1.5413e-05, -7.6942e-07, 1.6828e-08),
    16: (1.3344, -1.732e-03, 1.4203e-03, -1.4786e-04, -5.3944e-05, 1.7262e-05, -2.0495e-06, 1.2272e-07, -3.7058e-09, 4.5017e-11),
    17: (-1.5087, -2.4731e-02, 5.9788e-03, -1.0352e-03, 9.773e-05, -5.5131e-06, 2.3556e-07, -8.7856e-09, 2.0912e-10, -1.7636e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
