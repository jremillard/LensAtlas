"""US10209485B2/example-1: miniature camera lens, 4 elements, 2.5 mm, f/2.1. RayOptics 0.9.12.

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
    (0.0, -0.15, None),  # 1: stop
    (1.104, 0.428, (1.5443, 55.86)),
    (3.005, 0.332, None),
    (-7.371, 0.2, (1.6503, 21.54)),
    (-28.109, 0.191, None),  # 5
    (-1.931, 0.6, (1.5348, 55.66)),
    (-0.697, 0.036, None),
    (2.361, 0.447, (1.5348, 55.66)),
    (0.66, 0.232, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.614, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.672e-02, -1.127e-01, 5.258e-01, -8.809e-01, 0.0, 0.0, 0.0),
    3: (0.0, -4.268e-03, -4.674e-01, 1.381e+00, -3.296e+00, 5.946e-01, 0.0, 0.0),
    4: (0.0, -3.875e-01, -1.485e+00, 3.42e+00, -6.712e+00, 7.042e+00, 0.0, 0.0),
    5: (-9.778, -2.667e-02, -1.27e+00, 2.595e+00, -2.805e+00, 1.267e+00, 2.439e+00, 0.0),
    6: (0.0, 5.595e-01, -8.03e-01, 6.128e-01, -1.774e-01, -7.912e-03, 0.0, 0.0),
    7: (-4.016, -2.912e-01, 7.065e-01, -9.996e-01, 1.318e+00, -1.089e+00, 4.514e-01, -7.367e-02),
    8: (0.0, -4.937e-01, 4.315e-01, -3.89e-01, 2.94e-01, -1.318e-01, 3.04e-02, -2.822e-03),
    9: (-5.205, -2.377e-01, 2.1e-01, -1.57e-01, 7.757e-02, -2.371e-02, 3.981e-03, -2.761e-04),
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
