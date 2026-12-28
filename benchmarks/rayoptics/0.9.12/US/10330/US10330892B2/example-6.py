"""US10330892B2/example-6: camera lens, 8 elements, 10.78 mm, f/1.4. RayOptics 0.9.12.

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
EPD = 10.78 / 1.4
HALF_FIELD = 32.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.012, 1.441, (1.5443, 55.86)),  # 1
    (500.0, 0.182, None),
    (0.0, 0.025, None),  # 3: stop
    (31.059, 0.947, (1.5348, 55.66)),
    (104.847, 0.033, None),  # 5
    (6.665, 0.621, (1.6503, 21.54)),
    (4.265, 0.879, None),
    (14.405, 1.516, (1.5348, 55.66)),
    (-158.049, 0.03, None),
    (8.339, 0.784, (1.5348, 55.66)),  # 10
    (7.732, 1.821, None),
    (-113.609, 1.485, (1.5443, 55.86)),
    (-6.401, 0.03, None),
    (33.865, 2.055, (1.6142, 25.58)),
    (10.413, 0.98, None),  # 15
    (9.443, 1.067, (1.5348, 55.66)),
    (4.104, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.608, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -3.086e-04, -5.894e-05, 3.949e-06, -1.95e-07, 1.125e-09, 0.0, 0.0),
    2: (0.0, -1.119e-04, 5.614e-05, -3.523e-06, 5.667e-09, 0.0, 0.0, 0.0),
    4: (0.0, 1.145e-03, -2.107e-05, 2.641e-06, -2.871e-07, 6.407e-09, 0.0, 0.0),
    5: (0.0, 1.926e-04, -9.174e-06, -4.94e-06, 1.138e-07, 2.517e-09, 0.0, 0.0),
    6: (0.0, -8.542e-03, 8.311e-04, -5.645e-05, 1.774e-06, -1.678e-08, 0.0, 0.0),
    7: (0.0, -1.064e-02, 8.898e-04, -7.118e-05, 3.103e-06, -7.492e-08, 0.0, 0.0),
    8: (0.0, 6.364e-04, -2.378e-04, 1.354e-05, -4.16e-07, 0.0, 0.0, 0.0),
    9: (0.0, -1.035e-03, -1.291e-04, -8.13e-07, 2.915e-07, -4.761e-09, 0.0, 0.0),
    10: (0.0, -5.713e-03, -2.956e-05, -2.817e-06, 3.099e-07, 0.0, 0.0, 0.0),
    11: (0.0, -4.106e-03, -5.567e-05, 1.167e-06, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -5.672e-04, 1.634e-04, -2.484e-05, 6.637e-07, 0.0, 0.0, 0.0),
    13: (-2.119, 6.26e-08, 8.574e-05, -1.597e-05, 5.766e-07, 0.0, 0.0, 0.0),
    14: (0.0, -9.062e-04, -2.403e-05, -2.33e-05, 2.815e-06, -1.283e-07, 2.058e-09, 0.0),
    15: (0.0, -4.136e-04, -2.974e-04, 2.361e-05, -1.026e-06, 2.74e-08, -4.235e-10, 2.881e-12),
    16: (0.0, -8.951e-03, 1.626e-04, 1.011e-05, -4.948e-07, 8.047e-09, -4.607e-11, 0.0),
    17: (-4.03, -5.2e-03, 2.214e-04, -6.456e-06, 1.285e-07, -1.403e-09, 5.793e-12, 0.0),
}  # fmt: skip

ELEMENTS = {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
