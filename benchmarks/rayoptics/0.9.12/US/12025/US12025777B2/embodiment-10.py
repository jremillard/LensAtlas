"""US12025777B2/embodiment-10: wide-angle lens, 8 elements, 3.6 mm, f/1.78. RayOptics 0.9.12.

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
EPD = 3.6 / 1.78
HALF_FIELD = 48.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-7.904, 0.54, (1.566, 37.4)),  # 1
    (-7.044, 0.359, None),
    (0.0, -0.162, None),  # 3: stop
    (3.088, 0.528, (1.545, 56.1)),
    (-13.57, 0.035, None),  # 5
    (4.455, 0.25, (1.65, 21.5)),
    (3.615, 0.538, None),
    (-8.277, 0.325, (1.68, 18)),
    (-82.555, 0.03, None),
    (-818.657, 0.596, (1.544, 56)),  # 10
    (-56.016, 0.274, None),
    (10.294, 0.38, (1.566, 37.4)),
    (9.857, 0.03, None),
    (1.866, 0.496, (1.544, 56)),
    (5.829, 0.632, None),  # 15
    (1.553, 0.435, (1.566, 37.4)),
    (0.937, 0.5, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.147, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (15.104, -1.5846e-02, 7.0451e-03, 5.2793e-04, -2.8741e-04, 7.7583e-05, -1.3416e-05, 0.0, 0.0, 0.0),
    2: (-2.2316, -1.9604e-02, 1.739e-02, 7.9197e-04, -4.2811e-03, 2.7595e-03, -5.1341e-04, 0.0, 0.0, 0.0),
    4: (-0.82269, -1.5068e-02, 1.7632e-02, -4.2355e-02, 5.4787e-02, -3.4726e-02, 8.9272e-03, 0.0, 0.0, 0.0),
    5: (39.079, -9.8789e-02, 1.3397e-01, -1.7133e-01, 1.6591e-01, -1.0747e-01, 3.9828e-02, -5.9364e-03, 0.0, 0.0),
    6: (-37.99, -3.8806e-02, 5.9727e-02, -7.8633e-03, -6.0499e-02, 8.1064e-02, -4.5412e-02, 9.5279e-03, 0.0, 0.0),
    7: (-11.586, -5.8723e-03, -3.5465e-02, 9.8712e-02, -1.4752e-01, 1.1836e-01, -5.1454e-02, 9.0198e-03, 0.0, 0.0),
    8: (35.344, -6.3336e-02, -6.5283e-02, 9.1993e-02, -8.3674e-02, 4.4462e-02, -8.8888e-03, 0.0, 0.0, 0.0),
    9: (-1.0, 4.3092e-02, -1.7992e-01, 1.8448e-01, -1.0279e-01, 3.1935e-02, -4.091e-03, 0.0, 0.0, 0.0),
    10: (-80.0, 7.4056e-02, -1.2717e-01, 1.1101e-01, -5.2306e-02, 1.2372e-02, -1.1161e-03, 0.0, 0.0, 0.0),
    11: (-1.0, -8.9192e-02, 7.4391e-02, -5.4891e-02, 2.0059e-02, -9.0369e-04, -1.4872e-03, 3.0784e-04, 0.0, 0.0),
    12: (-58.106, -1.8584e-02, 4.2856e-02, -2.6464e-02, 5.0077e-03, 5.5971e-04, -3.5237e-04, 3.6028e-05, 0.0, 0.0),
    13: (-1.0, -1.2913e-01, 1.0091e-01, -3.7706e-02, 2.4594e-03, 2.5431e-03, -8.3599e-04, 1.0587e-04, -5.0305e-06, 0.0),
    14: (-5.5527, -2.9402e-03, 2.0231e-02, -2.1909e-02, 5.1296e-03, -1.7553e-04, -7.6595e-05, 9.8088e-06, -3.5448e-07, 0.0),
    15: (0.84206, 5.4376e-02, -5.1267e-03, -2.249e-02, 1.1408e-02, -2.6482e-03, 3.3351e-04, -2.197e-05, 5.9309e-07, 0.0),
    16: (-9.3287, -1.5659e-01, 2.6242e-02, 3.7821e-03, -1.9756e-03, 2.6114e-04, -1.0714e-06, -3.1906e-06, 3.1448e-07, -9.8467e-09),
    17: (-3.2757, -1.2442e-01, 6.3735e-02, -2.2636e-02, 5.3641e-03, -8.3853e-04, 8.5072e-05, -5.3727e-06, 1.9151e-07, -2.9383e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
