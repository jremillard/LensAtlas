"""US9772475B2/example-4: miniature camera lens, 7 elements, 6.37 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 6.37 / 2.1
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.767, 0.626, (1.5346, 56.1)),  # 1
    (-54.068, 0.08, None),  # 2: stop
    (-11.579, 0.254, (1.6355, 23.9)),
    (-33.982, 0.03, None),
    (13.11, 0.578, (1.5346, 56.1)),  # 5
    (-34.097, 1.08, None),
    (-2.595, 0.531, (1.6355, 23.9)),
    (-5.34, 0.071, None),
    (8.461, 0.67, (1.5346, 56.1)),
    (20.39, 0.396, None),  # 10
    (3.908, 0.726, (1.5346, 56.1)),
    (-53.272, 0.892, None),
    (-100.605, 0.96, (1.5346, 56.1)),
    (3.071, 0.45, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 15
    (0.0, 0.616, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -9.25e-03, -4.217e-03, -1.604e-04, 1.137e-04, -9.526e-05, -2.606e-05, 1.481e-05),
    2: (0.0, 1.2e-02, -4.517e-02, 2.779e-02, -8.608e-03, 1.105e-03, 3.494e-05, -1.162e-05),
    3: (0.0, 5.142e-02, -6.318e-02, 3.517e-02, -1.13e-02, 1.884e-03, -2.973e-05, -2.281e-05),
    4: (0.0, 5.179e-02, -4.356e-02, 1.625e-02, -3.173e-03, 3.828e-06, 1.945e-04, -3.704e-05),
    5: (0.0, 1.451e-02, -1.389e-02, 7.26e-03, -1.099e-03, 1.207e-04, -3.821e-05, 4.104e-06),
    6: (0.0, -1.623e-02, 3.82e-03, 1.098e-03, -4.868e-04, 5.218e-05, -1.199e-06, 3.269e-09),
    7: (0.0, -1.079e-02, 4.811e-03, 2.115e-03, -3.571e-04, -1.688e-04, 9.883e-06, 6.453e-06),
    8: (0.0, -2.524e-02, 9.124e-03, -5.58e-04, 2.475e-04, -1.174e-04, 9.584e-06, 1.122e-06),
    9: (0.0, -1.863e-02, 1.062e-05, -2.786e-04, -4.143e-06, -1.028e-05, 1.506e-06, -6.955e-07),
    10: (0.0, -1.545e-02, -3.165e-03, 1.732e-04, 1.233e-05, -1.601e-06, -1.334e-06, -3.675e-09),
    11: (0.0, -1.712e-02, 7.142e-05, -2.383e-04, -2.02e-05, 4.869e-06, 2.348e-07, -5.874e-08),
    12: (0.0, 5.335e-03, -2.69e-03, 1.764e-04, -1.881e-06, -8.073e-08, -4.802e-09, 1.438e-09),
    13: (0.0, -4.503e-02, 4.602e-03, -4.544e-05, -5.327e-06, -3.29e-07, -5.447e-09, 1.87e-09),
    14: (-6.853, -1.842e-02, 2.24e-03, -1.57e-04, 4.092e-06, 1.001e-07, -7.956e-09, 1.096e-10),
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
