"""US12601893B2/example-7: wide-angle lens, 8 elements, 4.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.48 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 47.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.998, 0.651, (1.544, 56)),  # 1: stop
    (6.447, 0.104, None),
    (9.339, 0.21, (1.68, 18.2)),
    (4.581, 0.148, None),
    (7.899, 0.338, (1.535, 55.7)),  # 5
    (-33.858, 0.324, None),
    (-18.821, 0.239, (1.635, 24)),
    (-66.887, 0.314, None),
    (6.71, 0.237, (1.567, 37.4)),
    (4.58, 0.262, None),  # 10
    (6.054, 0.365, (1.544, 56)),
    (-4.815, 0.339, None),
    (-4.837, 0.34, (1.671, 19.2)),
    (-3.999, 0.377, None),
    (11.2, 0.392, (1.535, 55.7)),  # 15
    (1.467, 0.25, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-2.215, 2.601e-02, 3.016e-02, -2.152e-01, 7.429e-01, -1.513e+00, 1.733e+00, -7.372e-01, -8.225e-01, 1.609e+00, -1.29e+00, 6.056e-01, -1.723e-01, 2.762e-02, -1.921e-03),
    2: (-40.612, -3.699e-02, 2.726e-01, -1.816e+00, 7.755e+00, -2.243e+01, 4.563e+01, -6.687e+01, 7.141e+01, -5.557e+01, 3.115e+01, -1.223e+01, 3.189e+00, -4.956e-01, 3.471e-02),
    3: (24.842, -6.124e-02, 3.889e-01, -2.893e+00, 1.511e+01, -5.235e+01, 1.241e+02, -2.058e+02, 2.407e+02, -1.972e+02, 1.103e+02, -3.971e+01, 8.018e+00, -5.554e-01, -4.361e-02),
    4: (12.56, 6.568e-03, -6.557e-01, 7.902e+00, -5.984e+01, 3.149e+02, -1.182e+03, 3.207e+03, -6.311e+03, 8.988e+03, -9.149e+03, 6.48e+03, -3.031e+03, 8.413e+02, -1.049e+02),
    5: (17.082, -1.602e-02, -2.782e-02, 5.755e-01, -5.322e+00, 3.156e+01, -1.271e+02, 3.579e+02, -7.166e+02, 1.023e+03, -1.034e+03, 7.203e+02, -3.291e+02, 8.859e+01, -1.064e+01),
    6: (-99.0, -2.99e-02, 1.782e-01, -1.985e+00, 1.448e+01, -7.162e+01, 2.456e+02, -5.952e+02, 1.032e+03, -1.285e+03, 1.139e+03, -7.003e+02, 2.84e+02, -6.829e+01, 7.371e+00),
    7: (-97.805, -8.44e-02, -4.124e-02, 8.076e-01, -7.021e+00, 3.549e+01, -1.205e+02, 2.886e+02, -4.972e+02, 6.184e+02, -5.503e+02, 3.413e+02, -1.401e+02, 3.417e+01, -3.749e+00),
    8: (-99.0, -8.331e-02, -1.896e-04, 1.41e-01, -3.619e-01, -7.709e-01, 6.416e+00, -1.806e+01, 3.046e+01, -3.426e+01, 2.646e+01, -1.393e+01, 4.79e+00, -9.719e-01, 8.837e-02),
    9: (-37.817, -1.998e-01, 2.386e-01, -4.638e-01, 6.297e-01, 6.659e-01, -5.088e+00, 1.129e+01, -1.472e+01, 1.265e+01, -7.396e+00, 2.925e+00, -7.504e-01, 1.129e-01, -7.56e-03),
    10: (1.058, -2.623e-01, 2.855e-01, -7.661e-01, 1.839e+00, -3.164e+00, 3.955e+00, -3.667e+00, 2.544e+00, -1.32e+00, 5.053e-01, -1.381e-01, 2.535e-02, -2.788e-03, 1.382e-04),
    11: (5.567, -1.604e-02, 5.798e-02, -1.023e-01, -5.804e-02, 2.63e-01, -3.039e-01, 2.008e-01, -8.699e-02, 2.565e-02, -5.132e-03, 6.727e-04, -5.349e-05, 2.175e-06, -2.716e-08),
    12: (-7.72, 5.409e-02, 6.313e-02, 1.223e-01, -6.576e-01, 1.032e+00, -9.219e-01, 5.419e-01, -2.214e-01, 6.419e-02, -1.318e-02, 1.877e-03, -1.763e-04, 9.818e-06, -2.454e-07),
    13: (-1.49, 1.981e-02, 1.197e-01, -1.783e-01, 1.168e-01, -6.139e-02, 4.83e-02, -3.75e-02, 1.937e-02, -6.425e-03, 1.392e-03, -1.969e-04, 1.757e-05, -8.989e-07, 2.014e-08),
    14: (-8.356, 5.251e-02, 2.385e-02, -1.967e-02, -6.399e-02, 1.01e-01, -7.08e-02, 3.008e-02, -8.509e-03, 1.663e-03, -2.267e-04, 2.121e-05, -1.302e-06, 4.731e-08, -7.718e-10),
    15: (-13.727, -1.954e-01, 1.814e-01, -1.54e-01, 8.846e-02, -3.293e-02, 8.272e-03, -1.453e-03, 1.823e-04, -1.646e-05, 1.061e-06, -4.775e-08, 1.424e-09, -2.533e-11, 2.033e-13),
    16: (-5.348, -1.216e-01, 1.054e-01, -7.136e-02, 3.343e-02, -1.082e-02, 2.459e-03, -3.985e-04, 4.643e-05, -3.893e-06, 2.325e-07, -9.643e-09, 2.636e-10, -4.271e-12, 3.104e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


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
