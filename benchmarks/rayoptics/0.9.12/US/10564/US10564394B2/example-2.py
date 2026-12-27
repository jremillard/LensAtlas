"""US10564394B2/example-2: wide-angle lens, 6 elements, 1.63 mm, f/2.39. RayOptics 0.9.12.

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
EPD = 1.63 / 2.39
HALF_FIELD = 60.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.809, 0.345, (1.5348, 55.66)),  # 1
    (1.202, 0.883, None),
    (0.0, -0.009, None),  # 3: stop
    (1.827, 0.697, (1.5443, 55.86)),
    (-1.405, 0.198, None),  # 5
    (23.439, 0.21, (1.6503, 21.54)),
    (2.312, 0.12, None),
    (-159.598, 0.737, (1.5348, 55.66)),
    (-0.747, 0.035, None),
    (-2.987, 0.31, (1.6391, 23.25)),  # 10
    (82.236, 0.051, None),
    (1.977, 0.41, (1.5348, 55.66)),
    (0.862, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.52, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.7111e-01, -3.49809e-01, 2.5418e-01, -1.06048e-01, 1.68999e-02, 0.0, 0.0),
    2: (0.531502, 4.86718e-01, 1.00383e+00, -5.01632e+00, 1.08784e+01, -8.0215e+00, 0.0, 0.0),
    4: (-3.36243, -4.24428e-02, -6.67505e-01, 2.84787e+00, -1.37578e+01, 0.0, 0.0, 0.0),
    5: (0.0, -4.06448e-01, -3.11136e-01, 1.11316e+00, -3.20483e+00, 0.0, 0.0, 0.0),
    6: (0.0, -8.91305e-01, -3.19409e-01, 2.99668e+00, -8.0566e+00, 7.22205e+00, 0.0, 0.0),
    7: (0.400696, -5.97792e-01, 5.61063e-01, -1.48239e-01, -4.60255e-01, 3.77686e-01, 0.0, 0.0),
    8: (0.0, -1.45604e-01, 7.35653e-01, -1.65845e+00, 2.04582e+00, -1.4425e+00, 3.8476e-01, 0.0),
    9: (-3.02592, -1.67774e-01, -3.02623e-02, 1.20562e+00, -2.984e+00, 3.57018e+00, -2.1625e+00, 5.29046e-01),
    10: (0.0, 3.05311e-01, -3.17984e-01, -8.51208e-02, 2.99387e-01, -2.60502e-01, 1.03329e-01, -1.50137e-02),
    11: (0.0, 4.19085e-01, -6.87332e-01, 5.47065e-01, -2.73205e-01, 8.64238e-02, -1.56533e-02, 1.21529e-03),
    12: (0.0, -1.74202e-01, -2.99644e-03, 1.37171e-03, 2.36033e-02, -1.47522e-02, 3.42094e-03, -2.95009e-04),
    13: (-6.45245, -1.28923e-01, 4.27165e-02, -1.64241e-02, 4.82842e-03, -3.35157e-04, -1.24427e-04, 1.68283e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
