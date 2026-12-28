"""US10598899B2/embodiment-1: miniature camera lens, 6 elements, 3.805 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.805 / 2
HALF_FIELD = 39.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.35, None),  # 1: stop
    (1.38956, 0.561, (1.5441, 56.04)),
    (5.57788, 0.082, None),
    (6.7773, 0.219, (1.6606, 20.4)),
    (2.91271, 0.285, None),  # 5
    (9.78303, 0.276, (1.5441, 56.04)),
    (15.13284, 0.108, None),
    (15.99095, 0.302, (1.6398, 23.27)),
    (6.37355, 0.31, None),
    (7.10532, 0.544, (1.5441, 56.04)),  # 10
    (-1.71605, 0.486, None),
    (-1.77685, 0.357, (1.5441, 56.04)),
    (3.36565, 0.4, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.253, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.00065558, -5.4375e-04, 8.6322e-02, -2.7718e-01, 5.3073e-01, -4.7154e-01, 1.7061e-01, 2.3864e-03),
    3: (0.082164, -1.0773e-01, 2.3195e-01, -5.121e-01, 1.3286e+00, -2.3469e+00, 2.3204e+00, -1.0053e+00),
    4: (-0.041642, -1.8689e-01, 2.4217e-01, -3.1336e-02, 2.3387e-01, -1.5627e+00, 2.5158e+00, -1.3823e+00),
    5: (0.012757, -1.3056e-01, 4.0016e-01, -9.3848e-01, 2.2252e+00, -3.2339e+00, 2.2792e+00, -4.7875e-01),
    6: (0.062201, -1.2857e-01, 1.6377e-01, -1.0951e+00, 2.1149e+00, -1.779e+00, -5.7415e-01, 1.2655e+00),
    7: (-3.8298, -3.2356e-01, 1.0662e+00, -3.2846e+00, 5.3838e+00, -5.0306e+00, 2.0854e+00, -6.391e-02),
    8: (2.3246, -6.0876e-01, 1.6135e+00, -3.5936e+00, 5.5683e+00, -5.5762e+00, 3.2341e+00, -8.1375e-01),
    9: (0.0026776, -5.0754e-01, 8.1161e-01, -1.0491e+00, 8.3855e-01, -2.1541e-01, -1.0293e-01, 5.317e-02),
    10: (-0.46253, -1.6682e-01, 3.351e-02, 2.1252e-02, -5.6884e-02, 4.5911e-02, -1.4595e-02, 1.6319e-03),
    11: (-5.0282, -2.8887e-02, -4.9679e-02, 7.3217e-02, -2.8189e-02, 2.8317e-03, 4.6712e-04, -8.4271e-05),
    12: (-7.6988, -2.3314e-01, 1.6864e-01, -5.7082e-02, 1.1976e-02, -1.6806e-03, 1.4928e-04, -6.2829e-06),
    13: (-31.205, -1.0881e-01, 6.8052e-02, -3.0327e-02, 8.5381e-03, -1.489e-03, 1.4455e-04, -5.8533e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
