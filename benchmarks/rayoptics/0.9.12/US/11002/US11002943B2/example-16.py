"""US11002943B2/example-16: miniature camera lens, 7 elements, 4.105 mm, f/1.87. RayOptics 0.9.12.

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
EPD = 4.105 / 1.87
HALF_FIELD = 37.515

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.739587, 0.598921, (1.5441, 56.1138)),  # 1
    (11.74576, 0.1, None),
    (4.594781, 0.22, (1.6612, 20.3532)),
    (2.200821, 0.196896, None),  # 4: stop
    (3.001538, 0.333024, (1.5441, 56.1138)),  # 5
    (4.949957, 0.220769, None),
    (12.04233, 0.308386, (1.5441, 56.1138)),
    (17.11235, 0.265994, None),
    (-7.00397, 0.297417, (1.5441, 56.1138)),
    (-7.82081, 0.110621, None),  # 10
    (2.821263, 0.520889, (1.5441, 56.1138)),
    (3.003035, 0.211839, None),
    (2.369754, 0.578763, (1.5348, 55.7115)),
    (1.48, 0.136479, None),
    (0.0, 0.21, (1.5182, 64.1973)),  # 15
    (0.0, 0.59, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.1283, -5.5e-03, 4.5e-03, -1.8e-02, 7.8e-03, 3.01e-02, -6.3e-02, 4.6e-02, -1.3e-02),
    2: (-30.976, -5.61e-02, 4.44e-02, 3.88e-02, -2.372e-01, 4.368e-01, -4.385e-01, 2.311e-01, -5.05e-02),
    3: (-55.147, -8.53e-02, 1.61e-02, 2.247e-01, -6.095e-01, 9.607e-01, -9.142e-01, 4.783e-01, -1.042e-01),
    4: (-6.2418, -4.92e-02, 1.65e-02, 1.209e-01, -3.038e-01, 4.429e-01, -3.247e-01, 1.012e-01, 1.8e-03),
    5: (1.4715, -1.98e-02, 1.81e-02, -2.874e-01, 8.872e-01, -1.6138e+00, 1.7719e+00, -1.012e+00, 2.34e-01),
    6: (-2.9758, -3.69e-02, 5.59e-02, -2.665e-01, 6.033e-01, -9.754e-01, 9.67e-01, -4.745e-01, 9.67e-02),
    7: (-55.862, -1.542e-01, 1.102e-01, -4.806e-01, 1.1073e+00, -1.6589e+00, 1.3653e+00, -5.002e-01, 5.86e-02),
    8: (-87.891, -1.44e-01, 1.419e-01, -5.705e-01, 1.2436e+00, -1.7221e+00, 1.4048e+00, -6.059e-01, 1.078e-01),
    9: (5.6449, -6.69e-02, 1.168e-01, -4.406e-01, 7.58e-01, -7.688e-01, 4.03e-01, -8.44e-02, 0.0),
    10: (28.194, -1.694e-01, 7.95e-02, -1.626e-01, 3.248e-01, -3.223e-01, 1.516e-01, -2.66e-02, 0.0),
    11: (-29.003, 2.37e-02, -2.637e-01, 2.396e-01, -1.608e-01, 7.35e-02, -2.59e-02, 4.9e-03, 0.0),
    12: (-43.551, 6.45e-02, -1.366e-01, 9.18e-02, -3.89e-02, 1.01e-02, -1.4e-03, 8e-05, 0.0),
    13: (-0.6727, -4.248e-01, 2.545e-01, -8.6e-02, 1.83e-02, -2.4e-03, 2e-04, -9e-06, 2e-07),
    14: (-0.8377, -3.391e-01, 2.016e-01, -9.75e-02, 3.28e-02, -7.1e-03, 9e-04, -6e-05, 2e-06),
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
