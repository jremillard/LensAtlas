"""US11561371B2/example-11: miniature camera lens, 8 elements, 6.66 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 6.66 / 1.9
HALF_FIELD = 34.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.523, 0.358, (1.6707, 19.2)),  # 1
    (2.985, 0.846, None),
    (0.0, -0.382, None),  # 3: stop
    (3.082, 0.746, (1.5445, 56.4)),
    (5.305, 0.073, None),  # 5
    (3.133, 0.922, (1.5445, 56.4)),
    (-260.625, 0.012, None),
    (3.674, 0.25, (1.6707, 19.2)),
    (2.55, 0.887, None),
    (39.993, 0.385, (1.6503, 21.5)),  # 10
    (24.784, 0.354, None),
    (-18.412, 0.318, (1.5348, 55.7)),
    (-28.151, 0.207, None),
    (12.139, 0.658, (1.6707, 19.2)),
    (-372.925, 0.499, None),  # 15
    (4.871, 0.503, (1.5445, 56.4)),
    (1.855, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.815, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, -1.974e-02, -1.716e-03, -1.116e-03, 9.962e-04, -3.584e-04, 8.193e-05, -1.195e-05, 1.011e-06, -3.508e-08),
    2: (0.0, -2.27e-02, -5.992e-03, 3.513e-03, -3.103e-03, 2.043e-03, -7.758e-04, 1.705e-04, -2.032e-05, 1.027e-06),
    4: (-2.839, 7.212e-03, -4.181e-03, 3.159e-03, -4.026e-03, 2.57e-03, -8.997e-04, 1.814e-04, -2.052e-05, 1.076e-06),
    5: (-100.0, 1.224e-02, -4.638e-02, 4.725e-02, -2.989e-02, 1.318e-02, -3.963e-03, 7.549e-04, -8.147e-05, 3.835e-06),
    6: (-6.091, -2.166e-02, 2.433e-02, -2.281e-02, 1.897e-02, -9.439e-03, 2.934e-03, -5.799e-04, 6.937e-05, -3.907e-06),
    7: (0.0, 2.405e-02, -2.01e-02, -1.203e-02, 2.474e-02, -1.565e-02, 5.684e-03, -1.267e-03, 1.615e-04, -8.857e-06),
    8: (0.0, -3.023e-02, 3.136e-02, -6.414e-02, 5.857e-02, -2.942e-02, 9.073e-03, -1.728e-03, 1.844e-04, -7.808e-06),
    9: (-4.102, -1.69e-02, 4.553e-02, -5.57e-02, 3.961e-02, -1.529e-02, 2.727e-03, 9.274e-05, -1.197e-04, 1.494e-05),
    10: (0.0, -4.092e-02, 1.334e-02, 6.728e-04, -5.723e-03, 4.72e-03, -2.656e-03, 1.021e-03, -2.208e-04, 1.979e-05),
    11: (0.0, -3.221e-02, -2.474e-02, 5.981e-02, -6.728e-02, 4.543e-02, -1.931e-02, 5.042e-03, -7.406e-04, 4.694e-05),
    12: (0.0, -1.261e-02, 9.419e-05, -1.94e-02, 1.963e-02, -1.045e-02, 3.103e-03, -4.725e-04, 2.453e-05, 6.173e-07),
    13: (0.0, 2.904e-02, -5.55e-02, 1.045e-02, 1.225e-02, -9.782e-03, 3.366e-03, -6.237e-04, 6.038e-05, -2.399e-06),
    14: (0.0, 7.452e-02, -9.795e-02, 3.936e-02, -6.555e-03, -7.74e-04, 5.85e-04, -1.187e-04, 1.157e-05, -4.538e-07),
    15: (0.0, 6.919e-02, -7.392e-02, 3.208e-02, -8.523e-03, 1.447e-03, -1.56e-04, 1.025e-05, -3.7e-07, 5.58e-09),
    16: (-3.766, -1.4e-01, 3.585e-02, -6.161e-03, 9.909e-04, -1.41e-04, 1.439e-05, -9.183e-07, 3.26e-08, -5.003e-10),
    17: (-8.17, -8.079e-02, 2.526e-02, -5.474e-03, 8.372e-04, -8.927e-05, 6.367e-06, -2.865e-07, 7.248e-09, -7.66e-11),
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
