"""US12189089B2/embodiment-4: wide-angle lens, 7 elements, 2.57 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 2.57 / 2.25
HALF_FIELD = 64.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.49, 0.447, (1.544, 56.11)),  # 1
    (12.891, 0.866, None),
    (0.0, -0.046, None),  # 3: stop
    (4.225, 0.302, (1.567, 37.4)),
    (18.409, 0.1, None),  # 5
    (11.081, 0.72, (1.535, 55.75)),
    (-1.653, 0.06, None),
    (3.308, 0.3, (1.661, 20.38)),
    (1.907, 0.465, None),
    (-4.561, 1.11, (1.544, 56.11)),  # 10
    (-1.027, 0.06, None),
    (-19.281, 0.45, (1.635, 23.9)),
    (-5.51, 0.079, None),
    (-12.368, 0.4, (1.635, 23.9)),
    (1.296, 0.514, None),  # 15
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.451, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.4225, 2.119e-01, -1.566e-01, 1.254e-01, -8.158e-02, 3.89e-02, -1.259e-02, 2.523e-03, -2.78e-04, 1.286e-05),
    2: (-82.29, 2.95e-01, -1.283e-01, 3.982e-02, 2.891e-01, -7.169e-01, 9.568e-01, -7.157e-01, 2.757e-01, -4.354e-02),
    4: (12.24, -6.014e-03, 3.406e-01, -4.954e+00, 3.73e+01, -1.747e+02, 5.1e+02, -9.057e+02, 8.961e+02, -3.793e+02),
    5: (0.0, 5.981e-02, -2.178e-02, -2.145e-01, 1.364e+00, -5.239e+00, 1.215e+01, -1.781e+01, 1.558e+01, -6.129e+00),
    6: (0.0, 3.44e-02, -6.861e-02, 1.024e-01, -2.604e-01, 5.302e-01, -5.502e-01, -3.142e-01, 1.089e+00, -5.516e-01),
    7: (-1.997, -2.184e-01, 5.169e-01, -8.238e-01, -5.978e-01, 5.638e+00, -1.203e+01, 1.31e+01, -7.474e+00, 1.777e+00),
    8: (-10.74, -2.857e-01, 6.316e-01, -1.555e+00, 2.85e+00, -3.633e+00, 3.088e+00, -1.664e+00, 5.068e-01, -6.518e-02),
    9: (-7.078, -6.175e-02, 7.072e-02, -1.049e-01, 1.387e-01, -1.26e-01, 7.372e-02, -2.743e-02, 5.972e-03, -5.83e-04),
    10: (3.942, 4.561e-02, 1.387e-02, -1.662e-02, 1.945e-02, -2.925e-02, 2.607e-02, -1.215e-02, 2.851e-03, -2.707e-04),
    11: (-3.242, -4.458e-02, -1.087e-02, 1.224e-01, -2.258e-01, 2.159e-01, -1.197e-01, 3.872e-02, -6.725e-03, 4.822e-04),
    12: (-55.17, -5.249e-02, 9.308e-02, -4.396e-02, -4.712e-02, 5.876e-02, -2.825e-02, 7.097e-03, -8.98e-04, 4.403e-05),
    13: (-5.691, -4.774e-02, 1.572e-01, -1.661e-01, 8.831e-02, -2.733e-02, 5.165e-03, -5.898e-04, 3.753e-05, -1.026e-06),
    14: (7.602, 1.85e-02, -1.08e-01, 8.311e-02, -3.055e-02, 6.523e-03, -8.52e-04, 6.716e-05, -2.931e-06, 5.417e-08),
    15: (-2.156, -1.876e-01, 9.791e-02, -3.553e-02, 9.301e-03, -1.752e-03, 2.288e-04, -1.948e-05, 9.667e-07, -2.106e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
