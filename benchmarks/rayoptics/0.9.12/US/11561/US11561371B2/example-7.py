"""US11561371B2/example-7: miniature camera lens, 8 elements, 6.29 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.29 / 1.8
HALF_FIELD = 35.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.535, 0.358, (1.6707, 19.2)),  # 1
    (2.985, 0.853, None),
    (0.0, -0.389, None),  # 3: stop
    (3.094, 0.709, (1.5445, 56.4)),
    (5.314, 0.072, None),  # 5
    (3.132, 0.916, (1.5445, 56.4)),
    (-263.456, 0.014, None),
    (3.67, 0.25, (1.6707, 19.2)),
    (2.543, 0.881, None),
    (16.842, 0.396, (1.6503, 21.5)),  # 10
    (21.598, 0.359, None),
    (-18.277, 0.3, (1.5348, 55.7)),
    (-27.946, 0.21, None),
    (12.335, 0.65, (1.6707, 19.2)),
    (-796.136, 0.478, None),  # 15
    (4.883, 0.482, (1.5445, 56.4)),
    (1.845, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.713, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.977e-02, -1.72e-03, -1.113e-03, 9.964e-04, -3.595e-04, 8.184e-05, -1.186e-05, 1.029e-06, -3.923e-08),
    2: (0.0, -2.292e-02, -6.076e-03, 3.509e-03, -3.11e-03, 2.043e-03, -7.757e-04, 1.706e-04, -2.031e-05, 1.029e-06),
    4: (-2.744, 7.156e-03, -4.365e-03, 3.127e-03, -4.035e-03, 2.567e-03, -8.999e-04, 1.816e-04, -2.046e-05, 1.068e-06),
    5: (-100.0, 1.264e-02, -4.618e-02, 4.729e-02, -2.989e-02, 1.317e-02, -3.966e-03, 7.542e-04, -8.154e-05, 3.911e-06),
    6: (-6.332, -2.181e-02, 2.427e-02, -2.283e-02, 1.897e-02, -9.435e-03, 2.935e-03, -5.806e-04, 6.887e-05, -4.103e-06),
    7: (0.0, 2.398e-02, -2.053e-02, -1.212e-02, 2.477e-02, -1.563e-02, 5.688e-03, -1.268e-03, 1.598e-04, -9.812e-06),
    8: (0.0, -3.07e-02, 3.175e-02, -6.4e-02, 5.858e-02, -2.942e-02, 9.078e-03, -1.725e-03, 1.846e-04, -9.067e-06),
    9: (-4.281, -1.71e-02, 4.544e-02, -5.586e-02, 3.961e-02, -1.526e-02, 2.739e-03, 9.482e-05, -1.202e-04, 1.417e-05),
    10: (0.0, -4.101e-02, 1.291e-02, 5.504e-04, -5.734e-03, 4.722e-03, -2.657e-03, 1.019e-03, -2.215e-04, 1.977e-05),
    11: (0.0, -3.17e-02, -2.466e-02, 5.981e-02, -6.729e-02, 4.543e-02, -1.93e-02, 5.043e-03, -7.406e-04, 4.685e-05),
    12: (0.0, -1.129e-02, 1.65e-04, -1.935e-02, 1.965e-02, -1.044e-02, 3.104e-03, -4.724e-04, 2.461e-05, 7.088e-07),
    13: (0.0, 2.916e-02, -5.543e-02, 1.044e-02, 1.225e-02, -9.783e-03, 3.365e-03, -6.238e-04, 6.037e-05, -2.396e-06),
    14: (0.0, 7.378e-02, -9.799e-02, 3.939e-02, -6.552e-03, -7.74e-04, 5.85e-04, -1.187e-04, 1.157e-05, -4.529e-07),
    15: (0.0, 6.938e-02, -7.39e-02, 3.208e-02, -8.522e-03, 1.447e-03, -1.56e-04, 1.025e-05, -3.7e-07, 5.596e-09),
    16: (-3.491, -1.399e-01, 3.585e-02, -6.161e-03, 9.909e-04, -1.41e-04, 1.439e-05, -9.185e-07, 3.259e-08, -4.961e-10),
    17: (-7.203, -8.144e-02, 2.526e-02, -5.474e-03, 8.373e-04, -8.927e-05, 6.366e-06, -2.865e-07, 7.247e-09, -7.625e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
