"""US10209485B2/example-4: miniature camera lens, 4 elements, 2.5 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 2.5 / 2.1
HALF_FIELD = 42.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.126, None),  # 1: stop
    (1.149, 0.429, (1.5443, 55.86)),
    (3.845, 0.312, None),
    (-4.009, 0.205, (1.6503, 21.54)),
    (-13.683, 0.169, None),  # 5
    (-2.895, 0.661, (1.5348, 55.66)),
    (-0.73, 0.044, None),
    (2.508, 0.435, (1.5348, 55.66)),
    (0.654, 0.271, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.584, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.097e-02, -2.031e-01, 8.869e-01, -1.961e+00, 0.0, 0.0, 0.0),
    3: (0.0, -7.734e-02, -4.961e-01, 6.684e-01, -1.875e+00, -3.164e+00, 5.54e+00, 0.0),
    4: (0.0, -5.25e-01, -1.055e+00, 3.316e+00, -9.032e+00, 1.268e+01, 0.0, 0.0),
    5: (45.11, -1.88e-01, -6.153e-01, 1.779e+00, -2.449e+00, 3.517e+00, -7.234e-01, 0.0),
    6: (0.0, 3.521e-01, -5.472e-01, 6.198e-01, -3.406e-01, 4.21e-02, 2.018e-03, 0.0),
    7: (-3.913, -2.534e-01, 5.865e-01, -8.981e-01, 1.319e+00, -1.106e+00, 4.453e-01, -6.954e-02),
    8: (0.0, -5.003e-01, 4.381e-01, -3.908e-01, 2.952e-01, -1.321e-01, 3.042e-02, -2.829e-03),
    9: (-4.785, -2.374e-01, 2.116e-01, -1.574e-01, 7.79e-02, -2.393e-02, 4.046e-03, -2.831e-04),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8}  # number: front surface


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
