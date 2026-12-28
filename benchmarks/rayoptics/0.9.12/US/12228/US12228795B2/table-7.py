"""US12228795B2/table-7: miniature camera lens, 7 elements, 5.05 mm, f/1.92. RayOptics 0.9.12.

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
EPD = 5.05 / 1.92
HALF_FIELD = 44.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.9086, 0.716, (1.546, 56)),  # 1: stop
    (6.5538, 0.06, None),
    (6.0211, 0.22, (1.689, 18.2)),
    (3.8292, 0.238, None),
    (20.2062, 0.308, (1.537, 55.7)),  # 5
    (-25.3303, 0.251, None),
    (-35.0542, 0.272, (1.679, 19.2)),
    (84.1481, 0.375, None),
    (15.0, 0.275, (1.641, 24)),
    (5.9721, 0.336, None),  # 10
    (7.1084, 0.73, (1.57, 37.4)),
    (-3.037, 0.53, None),
    (-18.764, 0.38, (1.537, 55.7)),
    (1.8394, 0.237, None),
    (0.0, 0.11, (1.519, 64.2)),  # 15
    (0.0, 0.763, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-2.0, 3.64e-02, -4.18e-02, 2.72e-01, -1.01e+00, 2.4e+00, -3.86e+00, 4.31e+00, -3.38e+00, 1.85e+00, -6.81e-01, 1.58e-01, -1.94e-02, 4.73e-04, 9.68e-05),
    2: (-46.6, -1.13e-02, 3.28e-02, -2.51e-01, 1.17e+00, -3.28e+00, 6.06e+00, -7.76e+00, 7.06e+00, -4.6e+00, 2.13e+00, -6.83e-01, 1.45e-01, -1.81e-02, 1.02e-03),
    3: (15.4, -3.94e-02, 2.62e-02, -5.69e-03, 1.31e-01, -5.61e-01, 1.19e+00, -1.58e+00, 1.44e+00, -9.36e-01, 4.46e-01, -1.54e-01, 3.66e-02, -5.24e-03, 3.3e-04),
    4: (7.0, -1.7e-02, -2.95e-02, 3.69e-01, -1.8e+00, 6.11e+00, -1.57e+01, 3.11e+01, -4.77e+01, 5.54e+01, -4.73e+01, 2.84e+01, -1.12e+01, 2.63e+00, -2.73e-01),
    5: (-1.0, 1.39e-02, -3.88e-01, 3.86e+00, -2.51e+01, 1.12e+02, -3.51e+02, 7.85e+02, -1.27e+03, 1.48e+03, -1.23e+03, 7.09e+02, -2.7e+02, 6.1e+01, -6.17e+00),
    6: (-1.0, -3.37e-02, 9.29e-02, -2.29e-01, -9.72e-01, 1.03e+01, -4.18e+01, 1.03e+02, -1.71e+02, 1.98e+02, -1.59e+02, 8.8e+01, -3.19e+01, 6.8e+00, -6.48e-01),
    7: (-1.0, -1.21e-01, 4.93e-01, -3.25e+00, 1.4e+01, -4.11e+01, 8.42e+01, -1.22e+02, 1.27e+02, -9.45e+01, 4.95e+01, -1.78e+01, 4.14e+00, -5.64e-01, 3.4e-02),
    8: (0.0, -9.76e-02, 3.13e-01, -2.03e+00, 9.13e+00, -2.83e+01, 6.12e+01, -9.47e+01, 1.06e+02, -8.58e+01, 4.98e+01, -2.01e+01, 5.37e+00, -8.51e-01, 6.04e-02),
    9: (15.8, -1.52e-01, 3.22e-02, 1.03e-01, 1.63e-01, -1.7e+00, 4.75e+00, -7.76e+00, 8.42e+00, -6.29e+00, 3.26e+00, -1.15e+00, 2.64e-01, -3.55e-02, 2.12e-03),
    10: (0.0, -1.83e-01, 9.49e-02, -6e-02, 6.92e-02, -8.67e-02, 7.52e-02, -4.31e-02, 1.69e-02, -4.62e-03, 8.84e-04, -1.16e-04, 9.99e-06, -5.06e-07, 1.14e-08),
    11: (6.6, 7.28e-03, -5.25e-02, 6.12e-02, -6.07e-02, 4.04e-02, -1.82e-02, 5.45e-03, -1.05e-03, 1.24e-04, -8.2e-06, 2.31e-07, 0.0, 0.0, 0.0),
    12: (-13.7, 4.29e-02, -3.36e-02, 4.92e-02, -5.35e-02, 3.38e-02, -1.38e-02, 3.81e-03, -7.34e-04, 9.89e-05, -9.27e-06, 5.91e-07, -2.44e-08, 5.89e-10, -6.29e-12),
    13: (16.6, -1.57e-01, 1.02e-01, -4.99e-02, 1.72e-02, -4.02e-03, 6.48e-04, -7.34e-05, 5.89e-06, -3.33e-07, 1.3e-08, -3.32e-10, 5.08e-12, -3.8e-14, 7.14e-17),
    14: (-8.71, -9.8e-02, 6.25e-02, -3.31e-02, 1.32e-02, -3.97e-03, 8.96e-04, -1.5e-04, 1.85e-05, -1.66e-06, 1.06e-07, -4.72e-09, 1.38e-10, -2.39e-12, 1.84e-14),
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
