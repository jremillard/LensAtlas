"""US12189089B2/embodiment-5: wide-angle lens, 7 elements, 2.45 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 2.45 / 2.25
HALF_FIELD = 64.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.285, 0.448, (1.544, 56.11)),  # 1
    (-93.733, 0.534, None),
    (5.0, 0.303, (1.567, 37.4)),
    (4.5, 0.113, None),
    (0.0, 0.009, None),  # 5: stop
    (12.536, 0.835, (1.535, 55.75)),
    (-1.32, 0.06, None),
    (3.744, 0.319, (1.661, 20.38)),
    (1.951, 0.416, None),
    (-4.761, 1.194, (1.544, 56.11)),  # 10
    (-0.982, 0.06, None),
    (-14.458, 0.45, (1.635, 23.9)),
    (-5.42, 0.06, None),
    (-14.974, 0.404, (1.635, 23.9)),
    (1.468, 0.527, None),  # 15
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.464, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-2.861, 2.125e-01, -1.953e-01, 2.018e-01, -1.704e-01, 1.058e-01, -4.49e-02, 1.217e-02, -1.884e-03, 1.259e-04),
    2: (99.0, 3.27e-01, -5.74e-01, 1.875e+00, -4.739e+00, 8.101e+00, -8.853e+00, 5.91e+00, -2.186e+00, 3.413e-01),
    3: (3.652, 4.043e-02, -6.537e-01, 4.178e+00, -1.856e+01, 5.62e+01, -1.125e+02, 1.417e+02, -1.011e+02, 3.1e+01),
    4: (-29.97, 4.065e-02, -5.074e-01, 8.29e+00, -7.803e+01, 4.539e+02, -1.637e+03, 3.591e+03, -4.396e+03, 2.31e+03),
    6: (12.85, -5.14e-02, -3.244e-01, 4.935e+00, -4.269e+01, 2.135e+02, -6.409e+02, 1.137e+03, -1.088e+03, 4.293e+02),
    7: (-1.56, -1.463e-01, 2.274e-01, -1.385e+00, 6.1e+00, -1.733e+01, 2.965e+01, -2.964e+01, 1.565e+01, -3.269e+00),
    8: (-10.27, -1.894e-01, 1.906e-01, -2.766e-01, 4.148e-01, -5.008e-01, 4.366e-01, -2.638e-01, 9.731e-02, -1.607e-02),
    9: (-7.827, -4.406e-02, -2.051e-02, 1.06e-01, -1.737e-01, 1.751e-01, -1.134e-01, 4.498e-02, -9.899e-03, 9.18e-04),
    10: (3.099, 3.606e-02, 4.501e-02, -9.141e-02, 1.246e-01, -1.128e-01, 6.44e-02, -2.218e-02, 4.219e-03, -3.418e-04),
    11: (-1.002, 2.778e-01, -3.82e-01, 4.613e-01, -4.595e-01, 3.332e-01, -1.576e-01, 4.531e-02, -7.126e-03, 4.676e-04),
    12: (-99.0, 1.424e-02, 3.364e-02, -7.787e-02, 5.581e-02, -2.963e-02, 1.251e-02, -3.633e-03, 6.065e-04, -4.269e-05),
    13: (3.516, -7.955e-02, 1.913e-01, -1.76e-01, 8.397e-02, -2.353e-02, 4.044e-03, -4.207e-04, 2.439e-05, -6.06e-07),
    14: (7.754, 1.846e-02, -9.537e-02, 7.093e-02, -2.554e-02, 5.4e-03, -7.066e-04, 5.656e-05, -2.547e-06, 4.955e-08),
    15: (-2.027, -1.016e-01, 1.436e-02, 7.221e-03, -4.389e-03, 1.109e-03, -1.596e-04, 1.346e-05, -6.169e-07, 1.185e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
