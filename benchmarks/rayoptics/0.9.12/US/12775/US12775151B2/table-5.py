"""US12775151B2/table-5: miniature camera lens, 8 elements, 6.28 mm, f/1.67. RayOptics 0.9.12.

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
EPD = 6.28 / 1.67
HALF_FIELD = 42.642

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.374, 0.975, (1.546, 55.99)),  # 1
    (6.928, 0.07, None),
    (6.57, 0.2, (1.689, 18.152)),
    (4.05, 0.276, None),  # 4: stop
    (6.002, 0.406, (1.546, 55.99)),  # 5
    (10.77, 0.412, None),
    (145.752, 0.257, (1.689, 18.152)),
    (20.114, 0.162, None),
    (53.454, 0.356, (1.571, 37.403)),
    (-26.68, 0.558, None),  # 10
    (7.24, 0.3, (1.571, 37.403)),
    (7.572, 0.461, None),
    (3.449, 0.496, (1.571, 37.403)),
    (6.527, 0.75, None),
    (-192.161, 0.43, (1.537, 55.735)),  # 15
    (2.627, 0.122, None),
    (0.0, 0.11, (1.519, 64.197)),
    (0.0, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-0.435, 2e-03, 1.16e-02, -3.18e-02, 6.15e-02, -8.3e-02, 8.11e-02, -5.82e-02, 3.08e-02, -1.19e-02, 3.32e-03, -6.45e-04, 8.26e-05, -6.24e-06, 2.1e-07),
    2: (7.97, -2.24e-02, 4.16e-04, 9.39e-02, -2.69e-01, 4.63e-01, -5.6e-01, 4.93e-01, -3.19e-01, 1.5e-01, -5.1e-02, 1.21e-02, -1.92e-03, 1.81e-04, -7.72e-06),
    3: (-5.26, -4.49e-02, 5.8e-02, -4.51e-02, 7.99e-02, -2.05e-01, 3.53e-01, -4e-01, 3.12e-01, -1.72e-01, 6.64e-02, -1.77e-02, 3.09e-03, -3.19e-04, 1.46e-05),
    4: (-2.91, -2.69e-02, 2.79e-02, 2.14e-02, -5.95e-02, -2.53e-02, 2.59e-01, -4.75e-01, 4.92e-01, -3.31e-01, 1.49e-01, -4.47e-02, 8.55e-03, -9.37e-04, 4.46e-05),
    5: (13.0, -2.18e-02, -3.53e-02, 3.52e-01, -1.68e+00, 4.88e+00, -9.39e+00, 1.25e+01, -1.18e+01, 7.97e+00, -3.82e+00, 1.27e+00, -2.78e-01, 3.62e-02, -2.12e-03),
    6: (46.8, -5.2e-03, -9.4e-02, 5.77e-01, -2.33e+00, 6.36e+00, -1.21e+01, 1.64e+01, -1.61e+01, 1.14e+01, -5.8e+00, 2.06e+00, -4.87e-01, 6.86e-02, -4.36e-03),
    7: (0.0, -2.48e-02, -9.17e-02, 4.5e-01, -1.57e+00, 3.73e+00, -6.23e+00, 7.48e+00, -6.53e+00, 4.16e+00, -1.91e+00, 6.19e-01, -1.34e-01, 1.75e-02, -1.05e-03),
    8: (0.0, -3.38e-02, 1.91e-02, -1.22e-01, 3.97e-01, -8.57e-01, 1.28e+00, -1.37e+00, 1.05e+00, -5.84e-01, 2.31e-01, -6.36e-02, 1.15e-02, -1.23e-03, 5.91e-05),
    9: (99.0, -3.13e-02, 1.32e-02, -3.51e-02, 8.31e-02, -1.29e-01, 1.36e-01, -1.02e-01, 5.58e-02, -2.18e-02, 6e-03, -1.13e-03, 1.37e-04, -9.66e-06, 3.02e-07),
    10: (-80.2, -3.37e-02, -9.32e-03, 6.18e-02, -1.59e-01, 2.44e-01, -2.43e-01, 1.64e-01, -7.73e-02, 2.57e-02, -5.97e-03, 9.5e-04, -9.85e-05, 6e-06, -1.62e-07),
    11: (0.0, -4.31e-02, 4.85e-02, -7.34e-02, 8.05e-02, -7.02e-02, 4.74e-02, -2.42e-02, 9.25e-03, -2.58e-03, 5.15e-04, -7.11e-05, 6.4e-06, -3.37e-07, 7.86e-09),
    12: (-20.8, -7.3e-02, 9.66e-02, -1.24e-01, 1.18e-01, -8.32e-02, 4.28e-02, -1.61e-02, 4.37e-03, -8.57e-04, 1.19e-04, -1.14e-05, 7.11e-07, -2.62e-08, 4.29e-10),
    13: (-24.9, -6.35e-03, -2.33e-02, 3.1e-02, -3.09e-02, 1.91e-02, -7.72e-03, 2.1e-03, -3.91e-04, 4.96e-05, -4.19e-06, 2.22e-07, -6.46e-09, 6.12e-11, 7.71e-13),
    14: (-72.3, -2.66e-02, 7.01e-03, 4.08e-03, -1.19e-02, 9.2e-03, -4.09e-03, 1.21e-03, -2.51e-04, 3.68e-05, -3.82e-06, 2.74e-07, -1.3e-08, 3.62e-10, -4.55e-12),
    15: (99.0, -2.12e-01, 1.43e-01, -6.56e-02, 2.02e-02, -4.24e-03, 6.28e-04, -6.76e-05, 5.36e-06, -3.13e-07, 1.34e-08, -4.07e-10, 8.36e-12, -1.04e-13, 5.97e-16),
    16: (-17.3, -1.1e-01, 7.1e-02, -3.11e-02, 9.53e-03, -2.09e-03, 3.33e-04, -3.94e-05, 3.47e-06, -2.28e-07, 1.09e-08, -3.73e-10, 8.57e-12, -1.18e-13, 7.39e-16),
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
