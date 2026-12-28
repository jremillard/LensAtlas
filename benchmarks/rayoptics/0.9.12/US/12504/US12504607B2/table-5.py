"""US12504607B2/table-5: miniature camera lens, 8 elements, 9.796 mm, f/1.7717. RayOptics 0.9.12.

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
EPD = 9.796 / 1.7717
HALF_FIELD = 39.0948

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.6698, 0.6944, (1.546, 56)),  # 1: stop
    (4.4874, 0.159, None),
    (4.1711, 1.0969, (1.546, 56)),
    (37.9813, 0.0811, None),
    (22.1942, 0.28, (1.667, 20.4)),  # 5
    (6.403, 0.3047, None),
    (8.9366, 0.5279, (1.57, 37.4)),
    (11.8072, 0.7806, None),
    (-69.2462, 0.5774, (1.667, 20.4)),
    (37.8465, 0.4985, None),  # 10
    (24.7188, 0.6136, (1.644, 23.5)),
    (31.4854, 0.6902, None),
    (5.4781, 0.6907, (1.57, 37.4)),
    (117.979, 0.4969, None),
    (4.4026, 0.425, (1.537, 55.7)),  # 15
    (2.0588, 2.1683, None),
    (0.0, 0.21, (1.518, 64.2)),
    (0.0, 0.3813, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-4.08, 7.33e-03, -1.26e-03, 1.89e-04, -2.17e-04, 2.13e-04, -1.38e-04, 5.83e-05, -1.68e-05, 3.38e-06),
    2: (-13.7, 9.03e-03, -6.21e-03, 1.62e-03, 1.29e-04, -4.59e-04, 3.02e-04, -1.17e-04, 3.05e-05, -5.47e-06),
    3: (-4.57, 7.33e-04, -6.94e-04, -1.1e-03, 2.01e-03, -1.76e-03, 1.05e-03, -4.36e-04, 1.3e-04, -2.78e-05),
    4: (23.4, -2.31e-03, -5.22e-03, 5.34e-03, -2.88e-03, 8.7e-04, -8.68e-06, -1.36e-04, 7.39e-05, -2.22e-05),
    5: (32.4, -1.63e-04, -5.92e-03, 6.9e-03, -3.83e-03, 9.89e-04, 2.01e-04, -3.15e-04, 1.53e-04, -4.52e-05),
    6: (5.98, -3.18e-03, -4.08e-03, 7.51e-03, -9.42e-03, 9.07e-03, -6.62e-03, 3.6e-03, -1.44e-03, 4.23e-04),
    7: (-11.2, -4.66e-03, 2.83e-03, -8.83e-03, 1.72e-02, -2.12e-02, 1.79e-02, -1.06e-02, 4.52e-03, -1.39e-03),
    8: (20.5, -5.39e-03, -1.53e-05, 2.74e-03, -7.17e-03, 1.09e-02, -1.06e-02, 7.05e-03, -3.29e-03, 1.09e-03),
    9: (96.4, -1.41e-02, 3.27e-03, -5.17e-03, 6.73e-03, -7.14e-03, 5.52e-03, -3.04e-03, 1.19e-03, -3.27e-04),
    10: (70.8, -1.78e-02, 1.1e-03, 6.99e-03, -1.39e-02, 1.48e-02, -1.06e-02, 5.39e-03, -1.98e-03, 5.23e-04),
    11: (75.7, -2.94e-02, 6.1e-03, 1.5e-03, -2.63e-03, 1.39e-03, -3.96e-04, 3.46e-05, 1.96e-05, -9.25e-06),
    12: (-96.5, -3.54e-02, 5.85e-03, 5.88e-04, -5.17e-04, -3.94e-05, 1.32e-04, -6.59e-05, 1.87e-05, -3.44e-06),
    13: (-4.88, 4.71e-03, -7.88e-03, 2e-03, -4.47e-04, 1.55e-04, -5.39e-05, 1.25e-05, -1.87e-06, 1.86e-07),
    14: (93.7, 2.16e-02, -2.19e-03, -4.58e-03, 2.72e-03, -8.36e-04, 1.68e-04, -2.35e-05, 2.38e-06, -1.74e-07),
    15: (-30.0, -7.13e-02, 3.06e-02, -1.1e-02, 2.93e-03, -5.35e-04, 6.76e-05, -6e-06, 3.77e-07, -1.68e-08),
    16: (-7.38, -4.87e-02, 1.86e-02, -5.92e-03, 1.43e-03, -2.51e-04, 3.22e-05, -3.01e-06, 2.06e-07, -1.03e-08),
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
