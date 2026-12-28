"""US11209615B2/embodiment-3: miniature camera lens, 6 elements, 3.492 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.492 / 2
HALF_FIELD = 42.395

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.302, None),  # 1: stop
    (1.226, 0.769, (1.5444, 55.82)),
    (6.061, 0.059, None),
    (-4.572, 0.21, (1.661, 20.53)),
    (-14.816, 0.232, None),  # 5
    (5.449, 0.281, (1.661, 20.53)),
    (5.104, 0.261, None),
    (-3.475, 0.26, (2.0027, 19.32)),
    (-3.446, 0.188, None),
    (10.637, 0.384, (1.5444, 55.82)),  # 10
    (3.664, 0.075, None),
    (1.487, 0.482, (1.5346, 55.69)),
    (1.152, 0.48, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.174, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-10.149, 5.8623e-01, -1.1491e+00, 2.1322e+00, -2.3768e+00, -5.6128e-01, 6.34e+00, -9.3136e+00, 5.9844e+00, -1.4925e+00),
    3: (-23.175, -1.9025e-01, 1.1485e-02, 9.112e-02, 6.6702e-01, -1.1844e+00, -4.1645e-01, 8.6216e-01, 6.7457e-01, -7.0807e-01),
    4: (-128.67, -1.1526e-01, 3.15e-01, 7.395e-01, -1.3172e+00, -3.8346e+00, 1.9885e+01, -3.7206e+01, 3.3149e+01, -1.154e+01),
    5: (-343.19, 8.5237e-02, 3.095e-01, 1.5933e+00, -4.1486e+00, -5.9608e+00, 5.2731e+01, -1.1552e+02, 1.1322e+02, -4.0415e+01),
    6: (-10.701, -2.2838e-01, -1.1476e-01, 2.8303e+00, -1.1802e+01, 2.3949e+01, -1.4386e+01, -3.1966e+01, 6.0542e+01, -3.0384e+01),
    7: (-123.79, -1.6504e-01, -8.5656e-02, 5.8181e-01, -8.714e-01, 5.3551e-01, 2.7261e-01, -5.528e-01, 1.1779e-01, 6.0459e-02),
    8: (3.9517, -7.7485e-02, -7.4798e-02, 2.6899e-02, 2.9914e-02, -6.3329e-03, -8.9422e-03, 1.7879e-02, 1.0724e-02, -1.0362e-02),
    9: (-108.5, -2.8438e-01, 5.8076e-01, -9.7847e-01, 1.0038e+00, -5.0586e-01, -7.1619e-03, 1.2271e-01, -4.8005e-02, 6.5958e-03),
    10: (25.175, -1.9165e-02, -3.6237e-02, 8.0145e-03, 3.3803e-03, -6.4223e-04, -8.4339e-04, -3.4094e-04, -1.2744e-05, 8.0387e-05),
    11: (-34.9, -8.8694e-02, 1.5227e-02, -7.1013e-04, -5.6282e-04, 1.3603e-05, 3.77e-05, 8.6317e-06, -1.8903e-07, -8.8406e-07),
    12: (-5.8124, -3.4894e-01, 1.9602e-01, -5.5392e-02, 7.9883e-03, -8.126e-05, -2.0165e-04, 3.9765e-05, -3.4597e-06, 1.1803e-07),
    13: (-5.5636, -1.4895e-01, 6.739e-02, -1.8021e-02, 2.5875e-03, -8.2816e-05, -3.6014e-05, 3.8177e-06, 2.532e-07, -3.6555e-08),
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
