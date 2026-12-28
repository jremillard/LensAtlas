"""US11782241B2/table-5: miniature camera lens, 8 elements, 5.427 mm, f/1.629. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.427 / 1.629
HALF_FIELD = 41.2645

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.632, 0.536, (1.546, 56.093)),  # 1
    (3.045, 0.07, None),
    (2.858, 0.666, (1.546, 56.093)),
    (62.406, 0.03, None),
    (6.485, 0.23, (1.678, 19.236)),  # 5: stop
    (3.539, 0.574, None),
    (101.434, 0.437, (1.546, 56.093)),
    (-21.866, 0.093, None),
    (-6.353, 0.35, (1.678, 19.236)),
    (-8.1, 0.32, None),  # 10
    (4.018, 0.41, (1.546, 56.093)),
    (4.261, 0.321, None),
    (3.256, 0.559, (1.546, 56.093)),
    (8.232, 0.494, None),
    (6.054, 0.46, (1.546, 56.093)),  # 15
    (1.958, 0.241, None),
    (0.0, 0.21, (1.518, 64.197)),
    (0.0, 0.69, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.701575, -5.407e-03, -1.701e-03, -9.793e-03, 1.32688e-02, -1.2767e-02, 7.1774e-03, -2.249e-03, 3.705e-04, -2.53e-05),
    2: (-19.78434, 3.21791e-02, -9.6192e-02, 5.46962e-02, -3.841e-03, -9.651e-03, 4.9024e-03, -1.048e-03, 9.762e-05, -2.35e-06),
    3: (-0.542074, -2.3522e-02, -1.076e-02, -2.6139e-02, 6.09223e-02, -4.3423e-02, 1.61779e-02, -3.545e-03, 4.694e-04, -3.37e-05),
    4: (30.283046, -4.0872e-02, 1.127756e-01, -1.98354e-01, 2.282292e-01, -1.70543e-01, 8.16647e-02, -2.398e-02, 3.8939e-03, -2.67e-04),
    5: (8.9398341, -8.4161e-02, 1.330782e-01, -2.01106e-01, 2.274929e-01, -1.76657e-01, 9.00727e-02, -2.8247e-02, 4.8689e-03, -3.49e-04),
    6: (2.7331038, -4.7264e-02, 3.66837e-02, -1.9967e-02, -1.908e-03, 1.8051e-02, -1.8422e-02, 9.9999e-03, -2.874e-03, 3.414e-04),
    7: (-41.25002, -1.9107e-02, -2.1358e-02, 3.37351e-02, -5.0668e-02, 4.61944e-02, -2.7391e-02, 1.01252e-02, -1.996e-03, 1.507e-04),
    8: (58.298408, 2.29724e-02, -1.1284e-01, 1.102449e-01, -7.3456e-02, 3.78089e-02, -1.7245e-02, 6.4318e-03, -1.478e-03, 1.429e-04),
    9: (8.1447501, 3.124e-02, -1.09445e-01, 7.4501e-02, 1.19562e-02, -4.647e-02, 3.06045e-02, -1.0021e-02, 1.6863e-03, -1.17e-04),
    10: (3.8558396, -3.326e-03, -5.8175e-02, 5.04283e-02, -1.583e-02, -1.322e-03, 2.7792e-03, -9.9e-04, 1.651e-04, -1.11e-05),
    11: (-38.01091, 6.42956e-02, -5.5388e-02, 2.62721e-02, -7.274e-03, 4.227e-04, 3.424e-04, -1.07e-04, 1.287e-05, -5.68e-07),
    12: (-51.63727, 5.46439e-02, -4.4974e-02, 2.5558e-02, -1.0107e-02, 2.5606e-03, -4.09e-04, 3.939e-05, -2.08e-06, 4.566e-08),
    13: (-11.06281, 4.93051e-02, -5.3751e-02, 2.14147e-02, -4.899e-03, 5.54e-04, -1.07e-05, -3.7e-06, 3.345e-07, -8.84e-09),
    14: (4.5270834, 8.42394e-02, -7.9555e-02, 3.33432e-02, -8.858e-03, 1.5389e-03, -1.73e-04, 1.212e-05, -4.8e-07, 8.204e-09),
    15: (0.484055, -6.7794e-02, -1.38e-02, 1.28084e-02, -3.171e-03, 4.162e-04, -3.25e-05, 1.522e-06, -3.95e-08, 4.391e-10),
    16: (-1.148523, -1.10511e-01, 2.58627e-02, -4.498e-03, 6.443e-04, -7.4e-05, 6.157e-06, -3.33e-07, 1.03e-08, -1.37e-10),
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
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
