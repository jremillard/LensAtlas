"""US11774713B2/example-2: miniature camera lens, 9 elements, 5.7 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.7 / 2
HALF_FIELD = 39.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.54, 0.694, (1.5443, 55.9)),  # 1: stop
    (22.503, 0.06, None),
    (4.894, 0.306, (1.6707, 19.2)),
    (3.153, 0.263, None),
    (8.006, 0.25, (1.6707, 19.2)),  # 5
    (7.069, 0.308, None),
    (-819.354, 0.371, (1.5443, 55.9)),
    (58.524, 0.026, None),
    (45.287, 0.366, (1.5443, 55.9)),
    (-96.99, 0.326, None),  # 10
    (13.273, 0.489, (1.5443, 55.9)),
    (-12.435, 0.344, None),
    (-2.85, 0.266, (1.6707, 19.2)),
    (-3.085, 0.075, None),
    (4.502, 0.554, (1.5443, 55.9)),  # 15
    (9.241, 0.586, None),
    (-49.535, 0.87, (1.5443, 55.9)),
    (2.719, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.494, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.275, 3.245e-04, -2.523e-04, 6.2e-04, -5.383e-04, 2.183e-04, -1.178e-05, -1.34e-05),
    2: (0.0, -1.76e-02, 2.26e-02, -1.42e-02, 4.934e-03, -7.596e-04, -4.397e-05, 1.937e-05),
    3: (-17.58, -2.228e-02, 2.352e-02, -1.366e-02, 4.927e-03, -9.068e-04, 1.843e-04, -2.711e-05),
    4: (-11.75, 2.047e-02, -1.418e-02, 1.189e-02, -5.511e-03, 1.96e-03, -3.852e-04, 2.21e-04),
    5: (0.0, -5.405e-03, -1.796e-03, 2.731e-04, 2.171e-04, 9.372e-05, 1.104e-04, 1.141e-05),
    6: (0.0, -3.92e-03, -3.133e-04, 4.448e-04, 2.185e-04, 8.921e-05, 1.61e-05, -8.973e-06),
    7: (0.0, -2.066e-02, -1.048e-02, -1.537e-04, -5.02e-04, 2.925e-04, 1.389e-04, 4.089e-06),
    8: (0.0, -7.81e-03, -1.217e-02, -1.516e-03, 2.051e-04, 1.892e-04, 8.015e-05, -7.353e-05),
    9: (0.0, -1.612e-02, -2.761e-03, 1.543e-03, 8.079e-05, 4.785e-05, 2.316e-06, -2.52e-05),
    10: (0.0, -4.538e-02, 3.551e-04, 1.559e-03, 4.931e-04, 5.556e-05, -3.749e-05, 5.005e-06),
    11: (0.0, -4.095e-02, -1.817e-04, -2.53e-03, 4.546e-06, 3.19e-04, 4.156e-05, -1.696e-05),
    12: (0.0, -5.205e-02, 1.027e-02, -2.148e-03, -1.283e-03, 1.13e-03, -2.68e-04, 2.13e-05),
    13: (0.6302, -1.011e-02, 2.162e-02, -1.219e-02, 4.163e-03, -6.792e-04, 2.93e-05, 2.256e-06),
    14: (-4.147, -1.798e-02, 1.536e-02, -8.551e-03, 2.351e-03, -3.049e-04, 1.707e-05, -4.111e-07),
    15: (0.0, -2.095e-02, 1.608e-04, -1.258e-03, 3.239e-04, -5.522e-05, 5.525e-06, -2.425e-07),
    16: (0.0, -5.255e-03, -9.33e-04, -5.384e-04, 1.13e-04, -7.993e-06, -1.924e-08, 2.525e-08),
    17: (0.0, -6.868e-02, 1.528e-02, -1.782e-03, 1.446e-04, -8.473e-06, 3.133e-07, -5.377e-09),
    18: (-4.573, -4.428e-02, 1.154e-02, -2.092e-03, 2.371e-04, -1.594e-05, 5.789e-07, -8.72e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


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
