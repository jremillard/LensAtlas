"""US12775151B2/table-1: miniature camera lens, 8 elements, 6.551 mm, f/1.57. RayOptics 0.9.12.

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
EPD = 6.551 / 1.57
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.763, 1.173, (1.546, 55.99)),  # 1
    (14.029, 0.05, None),
    (8.043, 0.21, (1.679, 19.238)),
    (4.406, 0.422, None),  # 4: stop
    (14.549, 0.345, (1.546, 55.99)),  # 5
    (29.993, 0.306, None),
    (634.005, 0.465, (1.679, 19.238)),
    (19.917, 0.107, None),
    (50.83, 0.423, (1.546, 55.99)),
    (-79.06, 0.545, None),  # 10
    (21.287, 0.469, (1.571, 37.403)),
    (14.362, 0.237, None),
    (2.927, 0.55, (1.546, 55.99)),
    (15.39, 1.026, None),
    (32.196, 0.43, (1.537, 55.735)),  # 15
    (2.499, 0.241, None),
    (0.0, 0.21, (1.519, 64.197)),
    (0.0, 0.79, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-0.38, 1.99e-03, 5.66e-03, -1.81e-02, 3.85e-02, -5.29e-02, 4.95e-02, -3.25e-02, 1.53e-02, -5.18e-03, 1.25e-03, -2.1e-04, 2.33e-05, -1.53e-06, 4.54e-08),
    2: (20.6, -2.56e-04, -3.12e-03, 9.15e-03, -1.23e-02, 8.9e-03, -1.45e-03, -3.75e-03, 4.27e-03, -2.45e-03, 8.81e-04, -2.07e-04, 3.11e-05, -2.7e-06, 1.04e-07),
    3: (-12.7, -6.26e-03, 3.48e-04, 6.92e-03, -5.72e-03, -4.68e-03, 1.67e-02, -2.05e-02, 1.51e-02, -7.49e-03, 2.55e-03, -5.88e-04, 8.85e-05, -7.84e-06, 3.1e-07),
    4: (-3.97, -1.94e-03, -6.29e-03, 3.26e-02, -6.9e-02, 9.17e-02, -7.55e-02, 3.24e-02, 2.52e-03, -1.28e-02, 8.5e-03, -3.05e-03, 6.51e-04, -7.76e-05, 3.98e-06),
    5: (6.12, -9.35e-03, -3.79e-03, 1.27e-02, -5.91e-02, 1.7e-01, -3.13e-01, 3.91e-01, -3.38e-01, 2.05e-01, -8.74e-02, 2.55e-02, -4.87e-03, 5.47e-04, -2.75e-05),
    6: (98.6, -8.49e-03, -3.09e-02, 1.4e-01, -4.45e-01, 9.46e-01, -1.4e+00, 1.48e+00, -1.14e+00, 6.31e-01, -2.51e-01, 6.99e-02, -1.29e-02, 1.42e-03, -7.04e-05),
    7: (0.0, -1.71e-02, 9.2e-03, -6.11e-02, 1.49e-01, -2.2e-01, 1.91e-01, -7.11e-02, -3.69e-02, 6.63e-02, -4.29e-02, 1.61e-02, -3.67e-03, 4.73e-04, -2.67e-05),
    8: (0.0, -9.37e-03, -2.52e-02, 7.52e-02, -1.5e-01, 2.04e-01, -1.97e-01, 1.38e-01, -7.06e-02, 2.65e-02, -7.17e-03, 1.37e-03, -1.73e-04, 1.3e-05, -4.42e-07),
    9: (99.0, -2.53e-02, -4.33e-03, 2.12e-03, 2.41e-02, -6.19e-02, 7.98e-02, -6.5e-02, 3.57e-02, -1.35e-02, 3.55e-03, -6.32e-04, 7.31e-05, -4.94e-06, 1.48e-07),
    10: (-65.2, -2.25e-02, -1.3e-02, 2.93e-02, -4.68e-02, 5.23e-02, -4.18e-02, 2.42e-02, -1.03e-02, 3.17e-03, -7.01e-04, 1.08e-04, -1.1e-05, 6.59e-07, -1.76e-08),
    11: (0.0, -5.21e-03, -2.78e-02, 5.76e-02, -6.97e-02, 5.69e-02, -3.35e-02, 1.45e-02, -4.58e-03, 1.06e-03, -1.76e-04, 2.04e-05, -1.56e-06, 7.05e-08, -1.43e-09),
    12: (-99.0, -2.65e-02, -6.41e-02, 1.1e-01, -1.03e-01, 6.63e-02, -3.13e-02, 1.09e-02, -2.78e-03, 5.17e-04, -6.89e-05, 6.38e-06, -3.89e-07, 1.4e-08, -2.25e-10),
    13: (-11.7, 6.99e-02, -9.3e-02, 7.75e-02, -5.05e-02, 2.44e-02, -8.63e-03, 2.22e-03, -4.13e-04, 5.54e-05, -5.27e-06, 3.47e-07, -1.5e-08, 3.8e-10, -4.31e-12),
    14: (4.89, 6.27e-02, -3.52e-02, 8.04e-03, -5.23e-04, -1.73e-04, 2.5e-05, 9.25e-06, -3.81e-06, 6.5e-07, -6.47e-08, 3.99e-09, -1.49e-10, 3.06e-12, -2.6e-14),
    15: (28.1, -9.3e-02, 2.98e-02, -8.65e-03, 2.18e-03, -4.04e-04, 5.32e-05, -5.05e-06, 3.5e-07, -1.77e-08, 6.46e-10, -1.66e-11, 2.85e-13, -2.93e-15, 1.37e-17),
    16: (-6.9, -6.09e-02, 2.28e-02, -7.17e-03, 1.74e-03, -3.13e-04, 4.15e-05, -4.05e-06, 2.91e-07, -1.53e-08, 5.86e-10, -1.59e-11, 2.9e-13, -3.21e-15, 1.64e-17),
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
