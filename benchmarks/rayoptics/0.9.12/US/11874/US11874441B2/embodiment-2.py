"""US11874441B2/embodiment-2: miniature camera lens, 9 elements, 6.528 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 6.528 / 1.6
HALF_FIELD = 42.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.513, None),  # 1: stop
    (3.289, 1.009, (1.5441, 55.93)),
    (12.169, 0.05, None),
    (18.39, 0.243, (1.6032, 28.29)),
    (17.426, 0.161, None),  # 5
    (4.274, 0.373, (1.68, 18.4)),
    (3.219, 0.464, None),
    (-22.606, 0.228, (1.68, 18.4)),
    (-20.507, 0.087, None),
    (18.41, 0.522, (1.5441, 55.93)),  # 10
    (65.194, 0.467, None),
    (16.652, 0.572, (1.5441, 55.93)),
    (-80.163, 0.121, None),
    (-4.531, 0.504, (1.6359, 23.82)),
    (-7.862, 0.29, None),  # 15
    (3.323, 0.819, (1.5441, 55.93)),
    (53.468, 1.324, None),
    (-7.138, 0.608, (1.5441, 55.93)),
    (4.412, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.119, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.16822, -3.5863e-04, 5.0147e-04, -6.0171e-04, 6.6108e-04, -3.7334e-04, 1.1559e-04, -1.8528e-05, 1.2427e-06, -7.6519e-09),
    3: (8.4852, -4.8362e-03, -9.6414e-03, 1.1201e-02, -5.1514e-03, 1.2143e-03, -1.2552e-04, -9.3725e-07, 5.7278e-07, 8.7852e-08),
    4: (-15.062, 1.0123e-02, -1.5085e-02, 1.1073e-02, -3.7988e-03, 5.9717e-04, -2.9478e-05, 7.6487e-06, -3.9416e-06, 5.2843e-07),
    5: (11.682, 2.7072e-02, -3.3526e-02, 2.8766e-02, -1.7488e-02, 7.6642e-03, -2.3419e-03, 4.6948e-04, -5.5027e-05, 2.9051e-06),
    6: (-1.3738, -6.6778e-03, -1.1981e-02, 8.0595e-03, -2.7156e-03, 5.9256e-04, -1.2531e-04, 2.5652e-05, -2.5211e-06, -5.3342e-08),
    7: (1.4186, -2.6988e-02, 1.8884e-02, -3.3913e-02, 3.4241e-02, -2.1043e-02, 8.0984e-03, -1.9206e-03, 2.5714e-04, -1.4944e-05),
    8: (-43.5, 4.558e-04, -9.0702e-04, -9.7937e-05, 1.3725e-05, 6.0514e-06, 6.0831e-07, -7.4704e-08, 7.7268e-08, 1.306e-07),
    9: (-11.881, 7.2197e-04, -2.2514e-04, -1.7347e-05, 5.051e-06, 1.0943e-06, -5.7529e-07, -4.3783e-07, -5.0213e-08, 1.193e-07),
    10: (84.66, -7.5208e-03, -1.4998e-02, 2.9843e-02, -3.4169e-02, 2.3676e-02, -1.0258e-02, 2.7126e-03, -4.0146e-04, 2.546e-05),
    11: (1000.0, -1.8828e-02, 2.1329e-05, 7.5258e-03, -1.0926e-02, 7.347e-03, -2.8719e-03, 6.6396e-04, -8.4369e-05, 4.5272e-06),
    12: (30.6, -3.8836e-02, 2.0935e-02, -1.5654e-02, 8.8256e-03, -3.3392e-03, 7.6492e-04, -1.0099e-04, 7.1945e-06, -2.2048e-07),
    13: (880.45, -3.7611e-02, 2.1104e-02, -1.9757e-02, 1.0448e-02, -3.0899e-03, 5.1835e-04, -4.72e-05, 2.0367e-06, -2.7124e-08),
    14: (0.061865, 1.6212e-02, -1.0774e-02, -1.6545e-03, 2.8294e-03, -9.6734e-04, 1.716e-04, -1.7397e-05, 9.5249e-07, -2.1792e-08),
    15: (4.2775, -1.9111e-03, -1.0736e-02, 6.3604e-03, -2.1496e-03, 4.6787e-04, -6.2059e-05, 4.8096e-06, -2.0052e-07, 3.4877e-09),
    16: (-0.67642, -1.3746e-02, 2.2236e-04, 1.0104e-04, -7.0311e-05, 1.1714e-05, -8.9081e-07, 3.5419e-08, -7.1723e-10, 5.8212e-12),
    17: (64.573, 2.1126e-02, -6.0296e-03, 9.597e-04, -1.3771e-04, 1.4697e-05, -9.7225e-07, 3.7021e-08, -7.4105e-10, 6.015e-12),
    18: (-3.37, -3.2269e-02, 5.3112e-03, -4.7205e-04, 3.7378e-05, -2.6527e-06, 1.3354e-07, -4.1251e-09, 6.9683e-11, -4.9382e-13),
    19: (-0.63488, -3.2198e-02, 5.5248e-03, -7.9017e-04, 8.1104e-05, -5.5213e-06, 2.3846e-07, -6.2551e-09, 9.1e-11, -5.6453e-13),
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
