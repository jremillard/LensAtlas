"""US12228795B2/table-1: miniature camera lens, 7 elements, 5.05 mm, f/1.93. RayOptics 0.9.12.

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
EPD = 5.05 / 1.93
HALF_FIELD = 44.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.9113, 0.718, (1.546, 56)),  # 1: stop
    (6.5617, 0.06, None),
    (6.0575, 0.22, (1.689, 18.2)),
    (3.8485, 0.235, None),
    (20.2062, 0.307, (1.537, 55.7)),  # 5
    (-25.3838, 0.25, None),
    (-35.0542, 0.273, (1.679, 19.2)),
    (80.2463, 0.373, None),
    (15.0035, 0.277, (1.641, 24)),
    (6.0549, 0.339, None),  # 10
    (7.1176, 0.723, (1.57, 37.4)),
    (-3.0458, 0.533, None),
    (-18.9611, 0.38, (1.537, 55.7)),
    (1.8285, 0.238, None),
    (0.0, 0.11, (1.519, 64.2)),  # 15
    (0.0, 0.761, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.99, 3.34e-02, -1.2e-02, 9e-02, -3.36e-01, 7.45e-01, -1.07e+00, 9.91e-01, -5.46e-01, 1.04e-01, 8.18e-02, -7.33e-02, 2.68e-02, -4.96e-03, 3.81e-04),
    2: (-45.9, -9.76e-03, 2.01e-02, -2.02e-01, 1.04e+00, -3.05e+00, 5.78e+00, -7.51e+00, 6.88e+00, -4.5e+00, 2.09e+00, -6.68e-01, 1.41e-01, -1.75e-02, 9.78e-04),
    3: (15.3, -3.72e-02, 2.36e-02, -4.22e-02, 4.11e-01, -1.6e+00, 3.66e+00, -5.63e+00, 6.13e+00, -4.81e+00, 2.71e+00, -1.07e+00, 2.8e-01, -4.33e-02, 2.99e-03),
    4: (6.97, -1.5e-02, -4.15e-02, 4.8e-01, -2.6e+00, 1.01e+01, -2.94e+01, 6.38e+01, -1.03e+02, 1.21e+02, -1.03e+02, 6.07e+01, -2.35e+01, 5.37e+00, -5.46e-01),
    5: (-1.0, 1.31e-02, -3.58e-01, 3.5e+00, -2.25e+01, 9.88e+01, -3.06e+02, 6.8e+02, -1.09e+03, 1.27e+03, -1.05e+03, 6.05e+02, -2.3e+02, 5.19e+01, -5.26e+00),
    6: (-1.0, -3.31e-02, 7.21e-02, 5.03e-02, -2.82e+00, 1.74e+01, -5.84e+01, 1.27e+02, -1.9e+02, 1.98e+02, -1.45e+02, 7.29e+01, -2.38e+01, 4.57e+00, -3.89e-01),
    7: (-1.0, -1.21e-01, 4.93e-01, -3.25e+00, 1.4e+01, -4.11e+01, 8.42e+01, -1.22e+02, 1.27e+02, -9.45e+01, 4.95e+01, -1.78e+01, 4.14e+00, -5.64e-01, 3.4e-02),
    8: (0.0, -1.03e-01, 3.76e-01, -2.49e+00, 1.13e+01, -3.5e+01, 7.57e+01, -1.17e+02, 1.3e+02, -1.04e+02, 5.98e+01, -2.4e+01, 6.34e+00, -9.95e-01, 7e-02),
    9: (16.7, -1.5e-01, 5.31e-03, 2.58e-01, -3.31e-01, -6.91e-01, 3.35e+00, -6.39e+00, 7.43e+00, -5.78e+00, 3.07e+00, -1.1e+00, 2.55e-01, -3.45e-02, 2.07e-03),
    10: (0.0, -1.81e-01, 8.99e-02, -4.1e-02, 3.12e-02, -4.14e-02, 4.02e-02, -2.48e-02, 1.02e-02, -2.88e-03, 5.69e-04, -7.7e-05, 6.8e-06, -3.53e-07, 8.16e-09),
    11: (6.59, 7.36e-03, -5.25e-02, 6.14e-02, -6.09e-02, 4.05e-02, -1.82e-02, 5.42e-03, -1.04e-03, 1.23e-04, -8.1e-06, 2.28e-07, 0.0, 0.0, 0.0),
    12: (-13.7, 4.38e-02, -3.62e-02, 5.19e-02, -5.53e-02, 3.48e-02, -1.41e-02, 3.91e-03, -7.52e-04, 1.01e-04, -9.5e-06, 6.05e-07, -2.5e-08, 6.02e-10, -6.42e-12),
    13: (17.2, -1.56e-01, 9.81e-02, -4.54e-02, 1.49e-02, -3.33e-03, 5.1e-04, -5.42e-05, 3.95e-06, -1.91e-07, 5.5e-09, -5.51e-11, -1.75e-12, 6.29e-14, -6.05e-16),
    14: (-8.53, -1.02e-01, 6.79e-02, -3.76e-02, 1.56e-02, -4.8e-03, 1.09e-03, -1.8e-04, 2.19e-05, -1.93e-06, 1.22e-07, -5.32e-09, 1.54e-10, -2.62e-12, 2e-14),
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
