"""US10641998B2/table-1: wide-angle lens, 6 elements, 1.802 mm, f/2.44. RayOptics 0.9.12.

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
EPD = 1.802 / 2.44
HALF_FIELD = 59.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.97342, 0.302, (1.5439, 55.95)),  # 1
    (3.91658, 0.179, None),
    (-6.32885, 0.359, (1.5439, 55.95)),
    (-3.67959, 0.0, None),
    (0.0, 0.046, None),  # 5: stop
    (-14.7778, 0.422, (1.5439, 55.95)),
    (-2.34626, 0.07, None),
    (2.38572, 0.237, (1.6614, 20.41)),
    (2.14919, 0.097, None),
    (-8.45484, 1.121, (1.5439, 55.95)),  # 10
    (-0.61894, 0.054, None),
    (1.35363, 0.348, (1.6355, 23.97)),
    (0.49402, 0.54, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.368, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (165.53, 2.4327e-01, -1.1902e-01, -2.8224e-02, 1.2087e-01, -2.3424e-01, 1.8854e-01, -7.4686e-02),
    2: (21.13, 3.4568e-01, 2.1109e-01, -2.1723e+00, 4.7395e+00, -7.7415e+00, 2.6019e+00, 2.6833e+00),
    3: (-41.155, 3.7906e-02, -1.2969e-01, -9.3862e-03, 2.9397e-01, 1.7041e+00, 2.8667e+00, -1.5802e+01),
    4: (-59.393, 3.4527e-02, 2.0354e-01, -7.7667e-01, 7.6443e+00, 1.0303e+02, 4.311e+02, -4.8231e+03),
    6: (0.0, -5.263e-03, -6.7852e-01, 1.2107e+00, 3.4524e+00, -2.6895e+01, -7.6426e+01, 1.3235e+03),
    7: (6.5938, -1.2846e+00, 4.4862e+00, -1.531e+01, 2.929e+01, -2.1878e+01, 2.8964e+00, -1.9982e+01),
    8: (5.3536, -1.4957e+00, 3.5717e+00, -1.064e+01, 2.055e+01, -1.7672e+01, 4.6277e+00, -1.5021e+00),
    9: (-17.053, -1.2619e-01, -5.8212e-01, 2.4934e+00, -5.2294e+00, 5.1076e+00, -1.7573e+00, -1.4922e-02),
    10: (35.466, 2.9688e-01, -6.8776e-01, 1.8483e+00, -3.5097e+00, 3.3235e+00, -1.1802e+00, 8.4335e-03),
    11: (-1.9882, 1.8926e-01, -9.8452e-01, 1.8645e+00, -2.1037e+00, 1.3614e+00, -3.7056e-01, 8.1927e-03),
    12: (-23.459, -3.9768e-02, -6.7189e-01, 1.1661e+00, -1.0942e+00, 5.3948e-01, -1.3197e-01, 1.3893e-02),
    13: (-3.8018, -2.3168e-01, 1.4071e-01, -4.0611e-02, -1.1577e-02, 1.2317e-02, -3.5227e-03, 3.6035e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
