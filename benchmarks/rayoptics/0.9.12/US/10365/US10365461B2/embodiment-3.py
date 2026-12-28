"""US10365461B2/embodiment-3: miniature camera lens, 7 elements, 3.87 mm, f/2.15. RayOptics 0.9.12.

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
EPD = 3.87 / 2.15
HALF_FIELD = 37.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.08, None),  # 1: stop
    (-43.974, 0.22, (1.6613, 20.37)),
    (10.993, 0.025, None),
    (1.802, 0.645, (1.5352, 56.09)),
    (-19.716, 0.718, None),  # 5
    (21.592, 0.22, (1.6355, 23.97)),
    (4.854, 0.121, None),
    (-14.157, 0.399, (1.8211, 24.06)),
    (-136.009, 0.288, None),
    (-2.435, 0.462, (1.882, 37.22)),  # 10
    (-1.151, 0.03, None),
    (17.852, 0.641, (1.5352, 56.09)),
    (3.095, 0.06, None),
    (3.256, 0.222, (1.6713, 19.24)),
    (1.404, 0.744, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 7.2412e-06, -1.2175e-02, 7.6112e-03, -4.2106e-02, 5.9238e-02, -1.4754e-02, -9.6631e-03),
    3: (0.0, 3.5735e-03, -5.1222e-02, 5.2702e-02, 4.4461e-03, -6.8053e-02, 5.9286e-02, -1.608e-02),
    4: (0.1072, -1.196e-02, -5.6736e-02, 9.598e-02, -5.4156e-02, -7.6741e-02, 1.1108e-01, -4.8543e-02),
    5: (0.0, -2.8838e-02, 5.4742e-02, -1.5028e-01, 1.3429e-01, 1.0417e-02, -1.0309e-01, 4.1455e-02),
    6: (0.0, -1.3e-01, -5.3524e-02, 4.4042e-02, -2.0667e-02, -4.0544e-03, 6.7477e-03, 1.5372e-03),
    7: (0.0, -4.6099e-02, -6.6702e-03, 2.1003e-02, 3.5577e-04, -4.867e-03, -3.1019e-03, 9.8785e-04),
    8: (0.0, -2.7312e-02, 4.4949e-02, 5.3622e-03, -1.6277e-02, 4.5114e-03, 4.0295e-04, -1.2158e-03),
    9: (0.0, -6.8694e-02, 3.1544e-02, -1.8415e-02, 7.5126e-03, -6.2193e-04, -9.7631e-04, 6.6552e-04),
    10: (0.39224, 2.2286e-02, 1.6763e-02, -2.6382e-03, -2.3446e-03, -6.7492e-04, 5.623e-04, -3.8397e-05),
    11: (-3.5209, -6.3092e-02, 4.3842e-02, -4.045e-03, -1.1272e-04, -1.8185e-04, -6.1846e-05, -1.6872e-05),
    12: (0.0, -4.6459e-03, -1.3309e-03, 1.3432e-04, 4.2288e-05, -3.3564e-06, -2.2323e-06, 2.6465e-07),
    13: (-37.781, -1.112e-02, -9.2637e-04, -1.9312e-04, -4.843e-05, 1.0249e-05, 3.2168e-07, -7.5268e-08),
    14: (-4.4995, -4.0332e-02, 3.8533e-03, -9.1241e-05, 3.0439e-05, 1.5853e-06, -9.2591e-07, 3.514e-08),
    15: (-6.2166, -2.9283e-02, 3.9152e-03, -1.0179e-04, -1.1173e-05, 1.0943e-06, 8.5735e-08, -2.2861e-08),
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
