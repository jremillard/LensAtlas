"""US12504607B2/table-11: miniature camera lens, 8 elements, 9.334 mm, f/1.7941. RayOptics 0.9.12.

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
EPD = 9.334 / 1.7941
HALF_FIELD = 40.45885

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.5389, 0.5651, (1.546, 56)),  # 1: stop
    (3.9835, 0.1213, None),
    (3.7155, 1.1672, (1.537, 55.7)),
    (23.2749, 0.0579, None),
    (15.0299, 0.28, (1.667, 20.4)),  # 5
    (5.9122, 0.3158, None),
    (9.1491, 0.4452, (1.537, 55.7)),
    (16.6063, 0.7885, None),
    (-23.4248, 0.5012, (1.667, 20.4)),
    (131.66, 0.4855, None),  # 10
    (89.0644, 0.6282, (1.644, 23.5)),
    (33.3967, 0.5268, None),
    (4.4961, 0.8207, (1.57, 37.4)),
    (121.552, 0.528, None),
    (4.342, 0.4, (1.537, 55.7)),  # 15
    (1.9705, 2.0537, None),
    (0.0, 0.21, (1.518, 64.2)),
    (0.0, 0.3833, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-5.93, 1.13e-02, -3.48e-03, 9.41e-04, -6.43e-04, 4.42e-04, -2.43e-04, 9.43e-05, -2.54e-05, 4.84e-06),
    2: (-20.5, 2.08e-02, -2.26e-02, 1.35e-02, -6.79e-03, 2.8e-03, -9.01e-04, 2.25e-04, -4.41e-05, 6.79e-06),
    3: (-4.79, -2.07e-03, 1.71e-04, -2.83e-03, 4.3e-03, -3.37e-03, 1.78e-03, -6.51e-04, 1.67e-04, -2.99e-05),
    4: (-61.9, -1.31e-03, -4.59e-03, 3.65e-03, -8.32e-04, -1.25e-03, 1.72e-03, -1.15e-03, 4.87e-04, -1.41e-04),
    5: (28.7, -1.19e-03, -3.92e-03, 4.64e-03, -2.55e-03, 2.57e-04, 8.49e-04, -7.99e-04, 3.94e-04, -1.25e-04),
    6: (5.88, -3.21e-03, -1.74e-03, 6.26e-03, -1.19e-02, 1.59e-02, -1.51e-02, 1.04e-02, -5.17e-03, 1.86e-03),
    7: (-11.7, -4.78e-03, 5.05e-03, -1.54e-02, 3.03e-02, -3.92e-02, 3.5e-02, -2.22e-02, 1.01e-02, -3.32e-03),
    8: (24.7, -5.53e-03, 1.79e-03, -3.41e-03, 5.02e-03, -5.33e-03, 4.54e-03, -3.14e-03, 1.7e-03, -6.94e-04),
    9: (-1.33, -1.66e-02, 2.09e-03, -2.08e-03, 4.07e-04, 1.91e-03, -3.54e-03, 3.39e-03, -2.07e-03, 8.53e-04),
    10: (96.5, -1.87e-02, -5.39e-04, 1.1e-02, -2.09e-02, 2.31e-02, -1.74e-02, 9.3e-03, -3.58e-03, 9.91e-04),
    11: (-96.2, -2.98e-02, 1.14e-02, -9.63e-03, 1.31e-02, -1.31e-02, 8.55e-03, -3.84e-03, 1.22e-03, -2.77e-04),
    12: (69.5, -4.32e-02, 6.37e-03, 4.01e-04, 1.24e-03, -1.86e-03, 1.11e-03, -3.98e-04, 9.54e-05, -1.58e-05),
    13: (-7.96, 6.31e-03, -1.42e-02, 5.96e-03, -1.69e-03, 3.68e-04, -6.67e-05, 9.32e-06, -8.77e-07, 4.54e-08),
    14: (-95.1, 2.69e-02, -1.04e-02, -4.97e-04, 1.61e-03, -6.46e-04, 1.46e-04, -2.19e-05, 2.3e-06, -1.71e-07),
    15: (-37.8, -7.4e-02, 2.67e-02, -8.15e-03, 2e-03, -3.47e-04, 4.19e-05, -3.55e-06, 2.15e-07, -9.34e-09),
    16: (-7.83, -5.07e-02, 1.75e-02, -4.75e-03, 9.93e-04, -1.56e-04, 1.8e-05, -1.53e-06, 9.48e-08, -4.27e-09),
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
