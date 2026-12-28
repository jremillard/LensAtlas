"""US12228795B2/table-3: miniature camera lens, 7 elements, 5.05 mm, f/1.92. RayOptics 0.9.12.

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
    (1.909, 0.718, (1.546, 56)),  # 1: stop
    (6.5707, 0.061, None),
    (6.0017, 0.22, (1.689, 18.2)),
    (3.8216, 0.239, None),
    (20.2062, 0.307, (1.537, 55.7)),  # 5
    (-25.9245, 0.249, None),
    (-35.0542, 0.271, (1.679, 19.2)),
    (87.4355, 0.378, None),
    (15.0, 0.274, (1.641, 24)),
    (5.9264, 0.334, None),  # 10
    (7.1068, 0.729, (1.57, 37.4)),
    (-3.0279, 0.531, None),
    (-18.5005, 0.38, (1.537, 55.7)),
    (1.846, 0.237, None),
    (0.0, 0.11, (1.519, 64.2)),  # 15
    (0.0, 0.763, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.99, 3.29e-02, -5.61e-03, 4.38e-02, -1.06e-01, -2.49e-02, 6.8e-01, -1.75e+00, 2.47e+00, -2.25e+00, 1.37e+00, -5.58e-01, 1.46e-01, -2.23e-02, 1.5e-03),
    2: (-46.4, -1.41e-02, 5.21e-02, -3.45e-01, 1.47e+00, -3.93e+00, 7.06e+00, -8.84e+00, 7.91e+00, -5.08e+00, 2.32e+00, -7.37e-01, 1.54e-01, -1.91e-02, 1.06e-03),
    3: (15.4, -4e-02, 3.19e-02, -3.85e-02, 2.68e-01, -9.47e-01, 1.95e+00, -2.63e+00, 2.48e+00, -1.67e+00, 8.16e-01, -2.82e-01, 6.57e-02, -9.14e-03, 5.66e-04),
    4: (7.0, -1.82e-02, -4.39e-03, 9.74e-02, 6.2e-02, -2.3e+00, 1.05e+01, -2.63e+01, 4.23e+01, -4.59e+01, 3.38e+01, -1.66e+01, 5.21e+00, -9.31e-01, 7.17e-02),
    5: (-1.0, 1.21e-02, -3.71e-01, 3.71e+00, -2.41e+01, 1.07e+02, -3.31e+02, 7.36e+02, -1.18e+03, 1.37e+03, -1.13e+03, 6.52e+02, -2.48e+02, 5.58e+01, -5.64e+00),
    6: (-1.0, -3.27e-02, 9.19e-02, -3.71e-01, 5.32e-01, 2.13e+00, -1.37e+01, 3.73e+01, -6.31e+01, 7.22e+01, -5.7e+01, 3.09e+01, -1.1e+01, 2.35e+00, -2.29e-01),
    7: (-1.0, -1.21e-01, 4.93e-01, -3.25e+00, 1.4e+01, -4.11e+01, 8.42e+01, -1.22e+02, 1.27e+02, -9.45e+01, 4.95e+01, -1.78e+01, 4.14e+00, -5.64e-01, 3.4e-02),
    8: (0.0, -1.01e-01, 3.43e-01, -2.15e+00, 9.38e+00, -2.84e+01, 6.06e+01, -9.28e+01, 1.03e+02, -8.28e+01, 4.77e+01, -1.92e+01, 5.1e+00, -8.04e-01, 5.69e-02),
    9: (11.9, -1.55e-01, 4.35e-02, 8.48e-02, 1.34e-01, -1.52e+00, 4.37e+00, -7.3e+00, 8.04e+00, -6.08e+00, 3.17e+00, -1.13e+00, 2.6e-01, -3.51e-02, 2.1e-03),
    10: (0.0, -1.85e-01, 1.05e-01, -8.72e-02, 1.09e-01, -1.24e-01, 9.87e-02, -5.37e-02, 2.03e-02, -5.43e-03, 1.03e-03, -1.34e-04, 1.14e-05, -5.77e-07, 1.3e-08),
    11: (6.6, 7.14e-03, -5.15e-02, 5.95e-02, -5.97e-02, 4.03e-02, -1.83e-02, 5.51e-03, -1.06e-03, 1.26e-04, -8.34e-06, 2.35e-07, 0.0, 0.0, 0.0),
    12: (-13.7, 4.2e-02, -3.28e-02, 4.87e-02, -5.4e-02, 3.47e-02, -1.43e-02, 4.02e-03, -7.84e-04, 1.07e-04, -1.01e-05, 6.53e-07, -2.72e-08, 6.63e-10, -7.16e-12),
    13: (16.3, -1.57e-01, 1.03e-01, -5.12e-02, 1.81e-02, -4.33e-03, 7.2e-04, -8.48e-05, 7.15e-06, -4.32e-07, 1.85e-08, -5.44e-10, 1.05e-11, -1.2e-13, 6.31e-16),
    14: (-8.83, -9.84e-02, 6.41e-02, -3.5e-02, 1.43e-02, -4.4e-03, 1e-03, -1.69e-04, 2.07e-05, -1.85e-06, 1.18e-07, -5.21e-09, 1.52e-10, -2.61e-12, 2.01e-14),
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
