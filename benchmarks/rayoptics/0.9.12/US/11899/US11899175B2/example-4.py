"""US11899175B2/example-4: wide-angle lens, 7 elements, 4.42 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.42 / 1.87
HALF_FIELD = 50.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.2104, 0.3469, (1.55, 56.11)),  # 1
    (-4.3658, 0.025, None),
    (2.252, 0.5179, (1.55, 56.11)),
    (4.0341, 0.1951, None),
    (0.0, 0.3257, None),  # 5: stop
    (-48.5593, 0.6657, (1.55, 56.11)),
    (-4.0927, 0.2976, None),
    (-5.3268, 0.3618, (1.68, 19.24)),
    (-22.067, 0.3995, None),
    (-5.3034, 0.4976, (1.57, 37.32)),  # 10
    (105.5162, 0.0987, None),
    (2.1745, 0.6928, (1.55, 56.11)),
    (-8.1395, 0.4365, None),
    (2.7136, 0.5826, (1.54, 55.87)),
    (1.2188, 0.5959, None),  # 15
    (0.0, 0.21, (1.52, 64.17)),
    (0.0, 0.5847, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.9037, 5.6979e-02, -3.1587e-02, 2.2253e-02, -1.1858e-02, 4.4341e-03, -1.1048e-03, 1.733e-04, -1.5421e-05, 5.9169e-07),
    2: (2.3462, 5.9214e-02, -3.5528e-02, 3.5146e-02, -2.6523e-02, 1.3905e-02, -4.7822e-03, 1.0237e-03, -1.2338e-04, 6.3848e-06),
    3: (-2.4428, -1.1667e-03, 2.8221e-02, -7.2221e-02, 1.2477e-01, -1.4065e-01, 1.0017e-01, -4.3804e-02, 1.0664e-02, -1.0992e-03),
    4: (-4.4631, -2.9582e-02, 2.4903e-02, -3.5409e-02, 4.8109e-02, -6.4551e-02, 6.3339e-02, -4.0063e-02, 1.4496e-02, -2.2553e-03),
    6: (-36.3884, -2.8201e-02, 2.399e-02, -1.9824e-01, 6.1589e-01, -1.1456e+00, 1.296e+00, -8.7886e-01, 3.2767e-01, -5.1696e-02),
    7: (2.3221, -5.7268e-02, -9.0396e-03, 3.6732e-04, 5.1372e-02, -1.2036e-01, 1.3532e-01, -8.5432e-02, 2.8758e-02, -4.0365e-03),
    8: (5.5359, -1.0332e-01, -9.2501e-03, -1.1228e-02, 6.8653e-02, -7.2511e-02, 4.2003e-02, -1.6663e-02, 4.5389e-03, -6.0267e-04),
    9: (-28.1052, -3.1087e-02, -3.726e-02, 4.121e-02, -2.7483e-02, 1.5639e-02, -7.1764e-03, 2.1937e-03, -3.6978e-04, 2.6024e-05),
    10: (-2.4371, 5.1317e-02, -1.2304e-02, -3.2795e-03, 2.845e-03, -7.6167e-04, 7.8081e-05, 4.5852e-06, -1.8084e-06, 1.2358e-07),
    11: (99.0, -1.1544e-01, 2.1471e-02, 3.1852e-02, -2.7606e-02, 1.0961e-02, -2.5062e-03, 3.3697e-04, -2.4826e-05, 7.7582e-07),
    12: (-10.5592, 1.0775e-01, -1.4242e-01, 1.378e-01, -1.1026e-01, 6.4686e-02, -2.7138e-02, 8.1846e-03, -1.7877e-03, 2.8305e-04),
    13: (0.32, 1.9919e-01, -1.0219e-01, 2.1337e-02, -1.9997e-03, 1.5853e-03, -1.3863e-03, 5.6895e-04, -1.3751e-04, 2.151e-05),
    14: (-17.9001, 5.599e-03, -1.0709e-01, 1.0563e-01, -6.003e-02, 2.1964e-02, -5.4173e-03, 9.322e-04, -1.1436e-04, 1.0087e-05),
    15: (-1.0035, -2.1003e-01, 9.0867e-02, -3.2993e-02, 9.5224e-03, -2.2099e-03, 4.1257e-04, -6.0364e-05, 6.7031e-06, -5.4999e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
