"""US12189089B2/embodiment-1: wide-angle lens, 7 elements, 2.8 mm, f/2.28. RayOptics 0.9.12.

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
EPD = 2.8 / 2.28
HALF_FIELD = 62.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-10.629, 0.357, (1.544, 56.11)),  # 1
    (7.152, 0.836, None),
    (0.0, -0.022, None),  # 3: stop
    (5.753, 0.337, (1.55, 45.2)),
    (-14.532, 0.03, None),  # 5
    (-14.387, 0.693, (1.535, 55.79)),
    (-1.572, 0.06, None),
    (3.916, 0.33, (1.661, 20.38)),
    (2.162, 0.507, None),
    (-5.051, 1.181, (1.544, 56.11)),  # 10
    (-1.07, 0.06, None),
    (-31.218, 0.395, (1.635, 23.9)),
    (-6.556, 0.122, None),
    (-12.116, 0.407, (1.635, 23.9)),
    (1.27, 0.521, None),  # 15
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.456, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (5.545, 1.875e-01, -1.059e-01, 6.152e-02, -8.002e-03, -2.583e-02, 2.666e-02, -1.239e-02, 2.808e-03, -2.496e-04),
    2: (-27.88, 2.776e-01, -1.208e-01, 2.123e-01, -3.124e-01, 4.271e-01, -3.619e-01, 1.997e-01, -5.733e-02, -2.33e-03),
    4: (0.2208, -3.247e-02, 5.356e-01, -6.91e+00, 4.766e+01, -2.021e+02, 5.341e+02, -8.605e+02, 7.747e+02, -2.996e+02),
    5: (13.35, 4.058e-02, -7.018e-02, -7.371e-01, 6.157e+00, -2.391e+01, 5.49e+01, -7.562e+01, 5.742e+01, -1.836e+01),
    6: (-30.58, 4.211e-02, -5.361e-02, -1.038e+00, 7.406e+00, -2.584e+01, 5.374e+01, -6.727e+01, 4.649e+01, -1.354e+01),
    7: (-1.695, -1.488e-01, 3.629e-01, -1.046e+00, 1.534e+00, -6.429e-01, -1.64e+00, 2.932e+00, -1.959e+00, 4.889e-01),
    8: (-6.373, -2.145e-01, 4.622e-01, -1.28e+00, 2.492e+00, -3.29e+00, 2.876e+00, -1.602e+00, 5.162e-01, -7.344e-02),
    9: (-7.808, -6.46e-02, 9.726e-02, -1.841e-01, 2.443e-01, -2.107e-01, 1.151e-01, -3.868e-02, 7.43e-03, -6.464e-04),
    10: (6.502, 3.112e-02, 9.071e-03, -2.563e-02, 5.116e-02, -6.531e-02, 5.14e-02, -2.361e-02, 5.796e-03, -5.897e-04),
    11: (-3.128, -3.724e-02, 4.264e-02, -6.364e-02, 3.93e-02, -2.987e-03, -9.84e-03, 5.86e-03, -1.367e-03, 1.163e-04),
    12: (73.91, -7.883e-02, 1.865e-01, -1.922e-01, 9.562e-02, -2.796e-02, 4.415e-03, -2.318e-04, -9.689e-06, -2.128e-07),
    13: (-7.154, -6.528e-02, 2.009e-01, -2.047e-01, 1.069e-01, -3.287e-02, 6.233e-03, -7.196e-04, 4.655e-05, -1.297e-06),
    14: (6.746, 2.207e-02, -1.145e-01, 8.754e-02, -3.208e-02, 6.843e-03, -8.951e-04, 7.065e-05, -3.073e-06, 5.589e-08),
    15: (-2.116, -1.812e-01, 9.011e-02, -3.088e-02, 7.692e-03, -1.413e-03, 1.842e-04, -1.586e-05, 7.965e-07, -1.75e-08),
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
