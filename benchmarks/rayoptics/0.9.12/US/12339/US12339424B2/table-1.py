"""US12339424B2/table-1: miniature camera lens, 8 elements, 8.155 mm. RayOptics 0.9.12.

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
EPD = 8.155 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 40.4966

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.234, 1.202, (1.546, 56)),  # 1: stop
    (26.65, 0.04, None),
    (9.269, 0.285, (1.644, 23.5)),
    (4.164, 0.451, None),
    (13.849, 0.505, (1.537, 55.7)),  # 5
    (94.75, 0.331, None),
    (418.688, 0.564, (1.644, 23.5)),
    (98.526, 0.737, None),
    (-33.561, 0.431, (1.546, 56)),
    (-26.31, 0.385, None),  # 10
    (14.163, 0.452, (1.57, 37.4)),
    (4.607, 0.174, None),
    (2.377, 0.55, (1.546, 56)),
    (21.284, 0.604, None),
    (39.157, 0.52, (1.537, 55.7)),  # 15
    (2.755, 1.583, None),
    (0.0, 0.21, (1.518, 64.2)),
    (0.0, 0.39, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.14, 6.96e-03, -8.61e-03, 1.38e-02, -1.33e-02, 8.44e-03, -3.69e-03, 1.15e-03, -2.58e-04, 4.2e-05),
    2: (95.4, -2.82e-02, 1.39e-01, -3.53e-01, 5.46e-01, -5.66e-01, 4.13e-01, -2.18e-01, 8.4e-02, -2.37e-02),
    3: (9.96, -3.42e-02, 1.41e-01, -3.8e-01, 6.16e-01, -6.65e-01, 5.05e-01, -2.78e-01, 1.11e-01, -3.27e-02),
    4: (0.711, -1.06e-02, 3.64e-02, -1.43e-01, 3.14e-01, -4.59e-01, 4.71e-01, -3.48e-01, 1.87e-01, -7.3e-02),
    5: (46.9, 2.13e-02, -1.16e-01, 3.57e-01, -7.22e-01, 9.87e-01, -9.47e-01, 6.53e-01, -3.29e-01, 1.21e-01),
    6: (95.0, -2.9e-03, 1.77e-02, -1.33e-01, 4.12e-01, -7.84e-01, 9.96e-01, -8.81e-01, 5.53e-01, -2.48e-01),
    7: (65.7, -3.1e-02, 1.09e-01, -4.37e-01, 1.06e+00, -1.72e+00, 1.95e+00, -1.58e+00, 9.27e-01, -3.94e-01),
    8: (-73.1, 2.42e-03, -6.27e-02, 1.6e-01, -2.73e-01, 3.14e-01, -2.54e-01, 1.47e-01, -6.19e-02, 1.9e-02),
    9: (-68.6, 4.57e-04, 1.1e-02, -5.81e-02, 9.56e-02, -9.51e-02, 6.47e-02, -3.15e-02, 1.12e-02, -2.91e-03),
    10: (70.1, 1.8e-02, -2.38e-02, -7.44e-03, 3.15e-02, -3.49e-02, 2.39e-02, -1.13e-02, 3.81e-03, -9.18e-04),
    11: (18.1, 7.06e-03, 3.08e-03, -1.42e-02, 1.31e-02, -7.6e-03, 3.1e-03, -9.26e-04, 2.04e-04, -3.31e-05),
    12: (-27.9, -5.37e-02, 2.03e-02, -2.89e-04, -4.99e-03, 3.22e-03, -1.13e-03, 2.56e-04, -3.96e-05, 4.27e-06),
    13: (-11.0, 4.11e-02, -6.25e-02, 4.57e-02, -2.38e-02, 8.49e-03, -2.12e-03, 3.77e-04, -4.86e-05, 4.53e-06),
    14: (16.5, 5.53e-02, -4.4e-02, 2.34e-02, -9.87e-03, 3.08e-03, -6.95e-04, 1.14e-04, -1.36e-05, 1.19e-06),
    15: (51.1, -8.35e-02, 2.99e-02, -7.42e-03, 1.81e-03, -3.94e-04, 6.36e-05, -7.24e-06, 5.83e-07, -3.33e-08),
    16: (-10.1, -5.15e-02, 2.01e-02, -5.86e-03, 1.29e-03, -2.18e-04, 2.78e-05, -2.66e-06, 1.88e-07, -9.79e-09),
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
