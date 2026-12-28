"""US10268023B1/embodiment-2: miniature camera lens, 7 elements, 3.904 mm, f/2.15. RayOptics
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
EPD = 3.904 / 2.15
HALF_FIELD = 37.415

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (6.267, 0.292, (1.8211, 24.06)),
    (2.224, 0.1, None),
    (2.086, 0.459, (1.854, 40.38)),
    (23.923, 0.05, None),  # 5
    (7.053, 0.552, (1.5346, 56.07)),
    (-20.024, 0.811, None),
    (27.675, 0.292, (1.6713, 19.24)),
    (4.739, 0.205, None),
    (-6.041, 0.729, (1.5346, 56.07)),  # 10
    (-1.014, 0.03, None),
    (58.713, 0.336, (1.5346, 56.07)),
    (2.449, 0.03, None),
    (1.777, 0.365, (1.5352, 56.12)),
    (0.955, 0.64, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-52.793, -5.0856e-02, 3.5823e-02, -9.9123e-03, -2.001e-02, 3.3196e-02, -2.0296e-02, 5.4145e-03),
    3: (-10.916, -2.7834e-02, 7.8918e-03, 1.2055e-02, -7.0145e-03, -2.5333e-03, 1.1039e-02, -6.5619e-03),
    4: (-1.1947, -5.0834e-02, 2.4858e-02, -1.2352e-02, 7.5084e-04, 1.5528e-03, -2.8445e-04, 1.0051e-04),
    5: (0.0, -4.3101e-03, 7.7436e-03, -2.1022e-03, 2.5725e-03, -4.0624e-03, 2.2576e-03, -3.8704e-05),
    6: (0.0, 3.766e-03, 1.7924e-02, 6.0416e-03, -2.2162e-03, -9.8261e-04, 2.8642e-04, 6.9108e-07),
    7: (132.45, -1.0857e-02, -4.5903e-03, -1.7123e-03, 5.8326e-04, 1.4449e-04, -2.223e-04, 1.2952e-05),
    8: (0.0, -1.454e-01, 3.9207e-02, -2.3632e-02, 7.8162e-03, 2.5823e-04, -3.9098e-07, -6.0697e-04),
    9: (-74.614, -7.5685e-02, 1.2108e-02, 2.573e-03, 7.2074e-04, 2.1751e-04, 4.0497e-05, -9.316e-06),
    10: (5.9197, -2.3941e-02, 2.6889e-02, -4.4046e-03, 1.1525e-03, -6.3671e-05, 4.6002e-05, -2.1812e-05),
    11: (-3.8939, -6.2924e-02, 3.3065e-02, -1.4593e-03, -2e-04, -2.4433e-05, 9.2853e-06, 1.6711e-05),
    12: (0.0, -2.5761e-02, 1.5532e-03, -7.624e-04, -9.4754e-05, -1.3899e-07, 1.5833e-05, 6.2007e-07),
    13: (-4.3592, -2.0444e-02, -1.9704e-03, 1.4991e-04, 2.0734e-05, -5.2247e-06, -1.4168e-07, 8.6646e-08),
    14: (-4.1446, -2.9212e-02, -7.9288e-05, 2.3125e-04, 2.1276e-05, -8.5761e-07, -3.4298e-07, -1.0803e-08),
    15: (-4.9116, -3.3592e-02, 4.4795e-03, -3.3672e-04, 2.891e-06, 1.6078e-06, -1.1487e-07, -5.4045e-09),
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
