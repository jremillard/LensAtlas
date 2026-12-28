"""US10598899B2/embodiment-2: miniature camera lens, 6 elements, 3.707 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.707 / 2
HALF_FIELD = 40.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.35, None),  # 1: stop
    (1.426, 0.54, (1.5441, 56.04)),
    (6.69666, 0.104, None),
    (7.26262, 0.24, (1.6606, 20.4)),
    (2.88337, 0.223, None),  # 5
    (8.28941, 0.399, (1.5441, 56.04)),
    (13.39059, 0.1, None),
    (14.02012, 0.3, (1.6398, 23.27)),
    (5.64043, 0.237, None),
    (7.89326, 0.639, (1.5441, 56.04)),  # 10
    (-1.50359, 0.45, None),
    (-1.79659, 0.349, (1.5441, 56.04)),
    (2.80996, 0.4, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.236, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.03001, -4.9062e-03, 9.7838e-02, -3.0189e-01, 5.1783e-01, -4.4915e-01, 2.0283e-01, -3.9863e-02),
    3: (7.4761, -1.0102e-01, 2.0986e-01, -4.9641e-01, 1.3373e+00, -2.3841e+00, 2.2795e+00, -8.9454e-01),
    4: (0.65983, -1.8719e-01, 2.5401e-01, -2.9911e-02, 2.4603e-01, -1.5992e+00, 2.4205e+00, -1.1719e+00),
    5: (-2.6424, -1.4499e-01, 4.5547e-01, -9.6951e-01, 2.0941e+00, -3.2131e+00, 2.5924e+00, -6.9704e-01),
    6: (13.828, -1.1925e-01, 1.2842e-01, -9.838e-01, 2.2771e+00, -2.062e+00, -1.2937e+00, 2.074e+00),
    7: (-1227.6, -3.5496e-01, 1.0945e+00, -3.2933e+00, 5.2979e+00, -4.993e+00, 2.2023e+00, -1.9272e-01),
    8: (-1944.7, -6.436e-01, 1.5628e+00, -3.6124e+00, 5.6009e+00, -5.5392e+00, 3.2378e+00, -8.3023e-01),
    9: (-26.444, -5.2754e-01, 7.9042e-01, -1.0451e+00, 8.4465e-01, -2.0723e-01, -9.7377e-02, 4.5187e-02),
    10: (-64.685, -1.723e-01, 2.9639e-02, 1.3099e-02, -5.9074e-02, 4.9503e-02, -1.4472e-02, 4.901e-04),
    11: (-4.0414, -1.8994e-02, -5.114e-02, 7.2708e-02, -2.8073e-02, 2.9036e-03, 4.7146e-04, -9.4502e-05),
    12: (-8.4749, -2.387e-01, 1.6965e-01, -5.7001e-02, 1.1966e-02, -1.6854e-03, 1.4857e-04, -6.1267e-06),
    13: (-22.391, -1.0889e-01, 6.8181e-02, -3.0296e-02, 8.5275e-03, -1.4891e-03, 1.4461e-04, -5.9102e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
