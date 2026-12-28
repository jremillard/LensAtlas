"""US9772475B2/example-5: miniature camera lens, 7 elements, 6 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 6 / 2.1
HALF_FIELD = 38.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.722, 0.535, (1.5346, 56.1)),  # 1
    (-46.957, 0.079, None),  # 2: stop
    (-20.768, 0.275, (1.6355, 23.9)),
    (34.881, 0.024, None),
    (14.193, 0.648, (1.5346, 56.1)),  # 5
    (-16.365, 1.11, None),
    (-2.414, 0.39, (1.6355, 23.9)),
    (-3.528, 0.063, None),
    (4.793, 0.547, (1.5346, 56.1)),
    (4.454, 0.426, None),  # 10
    (4.019, 0.94, (1.5346, 56.1)),
    (11.443, 0.436, None),
    (3.724, 1.018, (1.5346, 56.1)),
    (1.987, 0.52, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 15
    (0.0, 0.548, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -1.359e-02, -4.469e-03, -2.041e-03, 8.12e-04, 7.378e-05, -4.124e-05, -2.307e-07),
    2: (0.0, 1.08e-02, -4.66e-02, 2.929e-02, -8.414e-03, 9.44e-04, 2.773e-05, -1.172e-05),
    3: (0.0, 4.918e-02, -6.65e-02, 3.681e-02, -1.103e-02, 1.621e-03, -1.727e-04, 1.995e-05),
    4: (0.0, 5.289e-02, -4.723e-02, 1.66e-02, -3.536e-03, 2.018e-04, 9.148e-05, -1.815e-05),
    5: (0.0, 2.289e-02, -1.315e-02, 6.875e-03, -1.143e-03, 9.49e-05, -2.895e-05, 4.463e-06),
    6: (0.0, -1.38e-02, 1.696e-03, 2.492e-03, -8.062e-04, 1.068e-04, -2.532e-05, 3.318e-06),
    7: (0.0, -1.762e-02, 6.26e-03, 3.34e-03, -1.034e-03, -5.898e-05, 1.966e-05, 2.645e-06),
    8: (0.0, -2.423e-02, 9.781e-03, -3.939e-04, 3.744e-04, -1.535e-04, 8.418e-06, 2.799e-06),
    9: (0.0, -1.671e-02, 6.725e-04, 7.323e-06, 2.023e-06, -7.353e-06, 1.664e-06, -2.502e-07),
    10: (0.0, -1.851e-02, -3.809e-04, 8.922e-05, 8.701e-06, 1.083e-06, -5.314e-07, -2.072e-09),
    11: (0.0, -1.331e-02, -2.209e-03, 1.086e-05, -2.004e-05, 8.31e-07, 4.565e-07, -2.316e-08),
    12: (0.0, 5.541e-05, -4.116e-03, 3.528e-04, -5.49e-06, -1.607e-07, 7.459e-10, 1.183e-09),
    13: (0.0, -6.201e-02, 5.794e-03, -1.649e-04, -2.483e-06, -1.099e-07, -4.418e-09, 9.328e-10),
    14: (-3.861, -2.471e-02, 3.206e-03, -2.1e-04, 4.851e-06, 1.736e-07, -1.323e-08, 2.359e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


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
