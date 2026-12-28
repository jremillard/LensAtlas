"""US12775151B2/table-7: miniature camera lens, 8 elements, 6.318 mm, f/1.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 6.318 / 1.67
HALF_FIELD = 42.64

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.382, 1.0, (1.546, 55.99)),  # 1
    (7.764, 0.07, None),
    (6.424, 0.2, (1.689, 18.152)),
    (3.821, 0.281, None),  # 4: stop
    (6.228, 0.4, (1.546, 55.99)),  # 5
    (10.898, 0.389, None),
    (75.355, 0.277, (1.689, 18.152)),
    (18.856, 0.135, None),
    (29.921, 0.292, (1.571, 37.403)),
    (-57.905, 0.572, None),  # 10
    (7.283, 0.3, (1.62, 25.936)),
    (6.278, 0.401, None),
    (3.84, 0.487, (1.571, 37.403)),
    (13.429, 0.838, None),
    (-175.058, 0.43, (1.537, 55.735)),  # 15
    (2.622, 0.157, None),
    (0.0, 0.21, (1.519, 64.197)),
    (0.0, 0.65, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-0.468, 4.42e-03, 3.59e-03, -1.48e-02, 3.58e-02, -5.24e-02, 5.15e-02, -3.56e-02, 1.77e-02, -6.39e-03, 1.66e-03, -3.02e-04, 3.64e-05, -2.61e-06, 8.38e-08),
    2: (8.32, -3.35e-02, 9.63e-02, -2.39e-01, 4.86e-01, -7.45e-01, 8.35e-01, -6.84e-01, 4.11e-01, -1.8e-01, 5.69e-02, -1.26e-02, 1.84e-03, -1.61e-04, 6.33e-06),
    3: (-6.14, -4.75e-02, 9.85e-02, -1.51e-01, 2.24e-01, -3.09e-01, 3.64e-01, -3.42e-01, 2.45e-01, -1.31e-01, 5.02e-02, -1.34e-02, 2.37e-03, -2.47e-04, 1.15e-05),
    4: (-2.73, -2.72e-02, 4.59e-02, 8.78e-03, -2.47e-01, 7.78e-01, -1.45e+00, 1.83e+00, -1.63e+00, 1.03e+00, -4.65e-01, 1.45e-01, -2.99e-02, 3.66e-03, -2.01e-04),
    5: (13.0, -2.17e-02, 1.97e-02, -7.06e-02, 1.83e-01, -3.29e-01, 4.05e-01, -3.37e-01, 1.79e-01, -4.53e-02, -9.54e-03, 1.28e-02, -4.83e-03, 8.91e-04, -6.77e-05),
    6: (46.8, -1.97e-02, 6.49e-02, -3.96e-01, 1.51e+00, -3.9e+00, 7.01e+00, -8.94e+00, 8.2e+00, -5.39e+00, 2.52e+00, -8.08e-01, 1.69e-01, -2.06e-02, 1.1e-03),
    7: (0.0, -2.53e-02, -6.85e-02, 4.96e-01, -2.23e+00, 6.35e+00, -1.23e+01, 1.67e+01, -1.62e+01, 1.14e+01, -5.67e+00, 1.96e+00, -4.5e-01, 6.1e-02, -3.72e-03),
    8: (0.0, -3.57e-02, 9.34e-03, 3.04e-02, -2.04e-01, 4.98e-01, -7.35e-01, 7.27e-01, -5.03e-01, 2.47e-01, -8.61e-02, 2.08e-02, -3.33e-03, 3.17e-04, -1.37e-05),
    9: (-96.5, -4.79e-02, 2.99e-02, -2.87e-02, 1.15e-03, 3.04e-02, -3.28e-02, 1.06e-02, 5.96e-03, -7.27e-03, 3.28e-03, -8.32e-04, 1.25e-04, -1.03e-05, 3.66e-07),
    10: (-99.0, -4.46e-02, 1.66e-02, 4.78e-03, -6.22e-02, 1.2e-01, -1.3e-01, 9.14e-02, -4.41e-02, 1.49e-02, -3.54e-03, 5.74e-04, -6.08e-05, 3.79e-06, -1.05e-07),
    11: (0.0, -7.91e-02, 1.11e-01, -1.63e-01, 1.88e-01, -1.65e-01, 1.05e-01, -4.79e-02, 1.56e-02, -3.57e-03, 5.65e-04, -5.93e-05, 3.82e-06, -1.3e-07, 1.51e-09),
    12: (-32.5, -1.02e-01, 1.36e-01, -1.64e-01, 1.54e-01, -1.11e-01, 5.84e-02, -2.24e-02, 6.22e-03, -1.24e-03, 1.75e-04, -1.71e-05, 1.09e-06, -4.1e-08, 6.88e-10),
    13: (-20.8, -2.67e-02, 1.65e-02, -1.35e-02, 4.9e-03, -1.16e-03, 2.25e-04, -5e-05, 9.65e-06, -7.13e-07, -1.29e-07, 3.58e-08, -3.55e-09, 1.68e-10, -3.15e-12),
    14: (-18.4, -2.18e-02, 1.27e-02, -4.61e-03, -3.76e-03, 3.97e-03, -1.75e-03, 4.59e-04, -7.66e-05, 7.96e-06, -4.5e-07, 3.86e-09, 1.18e-09, -7.08e-11, 1.35e-12),
    15: (-99.0, -1.5e-01, 9.13e-02, -4.18e-02, 1.3e-02, -2.72e-03, 3.97e-04, -4.17e-05, 3.2e-06, -1.8e-07, 7.41e-09, -2.16e-10, 4.23e-12, -5e-14, 2.7e-16),
    16: (-18.5, -5.86e-02, 2.88e-02, -1.08e-02, 2.69e-03, -4.5e-04, 5.21e-05, -4.34e-06, 2.72e-07, -1.34e-08, 5.33e-10, -1.68e-11, 3.86e-13, -5.5e-15, 3.58e-17),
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
# From surface 16, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[15:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
