"""US10473897B2/embodiment-3: miniature camera lens, 7 elements, 3.801 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 3.801 / 2.3
HALF_FIELD = 38.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.04, None),  # 1: stop
    (43.785, 0.2, (1.6713, 19.24)),
    (16.083, 0.189, None),
    (2.76, 0.421, (1.5445, 55.99)),
    (-7.318, 0.03, None),  # 5
    (3.188, 0.209, (1.7174, 29.5)),
    (2.678, 0.532, None),
    (9.869, 0.475, (1.6713, 19.24)),
    (3.779, 0.127, None),
    (-10.349, 1.273, (1.5388, 56.07)),  # 10
    (-0.821, 0.02, None),
    (25.858, 0.2, (1.9108, 35.25)),
    (4.15, 0.457, None),
    (9.162, 0.2, (1.5388, 56.07)),
    (0.969, 0.464, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -5.6554e-02, 6.5815e-02, -4.1134e-02, 5.8874e-03, -4.9396e-02, 9.0729e-02, -4.4304e-02),
    3: (69.003, -7.6686e-02, 9.184e-02, 3.5162e-02, -2.2472e-01, 1.0575e-01, 1.7026e-01, -1.4231e-01),
    4: (-13.978, 1.9824e-02, -1.9725e-02, -1.4842e-03, -8.7673e-02, -8.3678e-02, 2.2685e-01, -1.5445e-01),
    5: (-23.147, -6.428e-02, -5.257e-02, 9.9307e-02, -1.827e-01, 2.3935e-02, 1.2654e-01, -8.5703e-02),
    6: (0.0, -5.101e-02, -5.2093e-02, 8.7148e-02, -6.4771e-02, -1.1827e-02, 7.1724e-02, -3.2182e-02),
    7: (0.0, -6.5863e-02, -4.8318e-02, 5.3123e-02, -2.4709e-02, -3.484e-02, 4.669e-02, -1.3266e-02),
    8: (-174.17, -1.1458e-01, -1.3229e-02, -2.228e-02, 2.6071e-02, 1.5359e-02, -2.9026e-02, 1.1086e-02),
    9: (5.2298, -1.0506e-01, 2.3815e-03, 2.9972e-03, 6.9637e-04, 1.7775e-03, -9.7191e-04, 1.4697e-04),
    10: (26.94, 1.9906e-03, 2.2443e-02, -8.5675e-03, 1.5043e-04, 1.0429e-03, 6.0207e-05, -1.7069e-04),
    11: (-3.4846, -6.5714e-02, 3.3344e-02, -4.9838e-04, -4.0351e-04, -1.0445e-04, -2.8192e-05, 6.1658e-06),
    12: (125.5, -1.7111e-02, -1.4576e-03, -3.4154e-04, -2.5163e-04, 2.3494e-05, 1.0665e-05, 1.0508e-06),
    13: (-70.657, -1.6635e-02, -1.8045e-03, -1.5464e-04, 1.9158e-05, 6.3431e-06, 1.4794e-06, 2.9459e-07),
    14: (-131.65, -4.2519e-02, 2.3484e-03, 2.8245e-04, 1.7048e-05, -2.9079e-07, -2.3431e-07, -8.607e-08),
    15: (-6.6032, -3.1889e-02, 4.1587e-03, -3.4106e-04, -2.1011e-06, 6.5375e-07, 1.8909e-07, -2.4458e-08),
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
