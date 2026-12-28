"""US10295795B1/embodiment-1: miniature camera lens, 7 elements, 3.979 mm, f/2.05. RayOptics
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
EPD = 3.979 / 2.05
HALF_FIELD = 37.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.982, 0.18, (1.7225, 29.23)),
    (2.22, 0.102, None),
    (2.786, 0.592, (1.5445, 55.99)),
    (-11.318, 0.03, None),  # 5
    (12.863, 0.14, (1.6713, 19.24)),
    (6.873, 0.429, None),
    (13.912, 0.497, (1.7225, 29.23)),
    (4.84, 0.343, None),
    (-15.018, 1.049, (1.5352, 56.12)),  # 10
    (-1.119, 0.02, None),
    (7.392, 0.533, (1.5352, 56.12)),
    (4.73, 0.2, None),
    (6.14, 0.407, (1.5352, 56.12)),
    (1.332, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.46, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.99243, -2.1307e-02, -7.1043e-03, 6.335e-03, 6.092e-03, -2.9017e-03, -1.5517e-03, 0.0),
    3: (-1.5478, -1.3411e-02, -1.0242e-03, 1.4701e-02, 8.553e-03, -6.2621e-03, 7.1722e-03, 0.0),
    4: (-6.4566, -1.5292e-02, -1.6892e-02, -1.966e-02, 2.2893e-03, 1.3792e-02, -1.364e-02, 0.0),
    5: (107.13, -7.1618e-02, -1.52e-02, -1.0515e-02, 1.2421e-03, 2.2453e-03, -3.7888e-03, -3.4394e-04),
    6: (0.0, -7.8011e-03, 3.7462e-03, 2.7226e-03, -7.0871e-03, -1.7799e-03, -1.6388e-04, 3.887e-04),
    7: (0.0, -9.2938e-04, 1.0328e-02, 2.4061e-03, -1.5842e-03, -3.5106e-03, 3.9343e-04, -3.4268e-04),
    8: (13.048, -1.0928e-01, -1.4285e-02, -8.7314e-03, 9.5933e-03, 6.846e-03, 6.0874e-04, -2.0344e-03),
    9: (7.9566, -7.2889e-02, -6.7721e-03, -1.0303e-03, -9.4127e-04, 3.1555e-04, 0.0, 0.0),
    10: (12.023, -1.83e-03, 1.4557e-02, -8.8039e-03, -8.9051e-05, 4.5903e-04, 0.0, 0.0),
    11: (-2.7167, -6.7713e-02, 1.9055e-02, -1.9958e-03, 6.6729e-04, 0.0, 0.0, 0.0),
    12: (8.244, -2.0525e-02, 1.8122e-03, 5.0242e-05, -3.7712e-05, 0.0, 0.0, 0.0),
    13: (-1.1432, -1.9413e-03, -5.9711e-05, -3.129e-06, 9.8378e-07, 0.0, 0.0, 0.0),
    14: (-0.42012, 1.9165e-04, -2.3524e-04, -1.4199e-05, 5.3821e-07, 0.0, 0.0, 0.0),
    15: (-4.9905, -1.0157e-02, 1.9453e-03, -2.1461e-04, 7.6939e-06, 0.0, 0.0, 0.0),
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
