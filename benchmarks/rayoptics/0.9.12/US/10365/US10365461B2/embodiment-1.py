"""US10365461B2/embodiment-1: miniature camera lens, 7 elements, 3.879 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.879 / 2.2
HALF_FIELD = 37.405

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.12, None),  # 1: stop
    (-4.767, 0.231, (1.6613, 20.37)),
    (-5.959, 0.025, None),
    (2.068, 0.568, (1.5352, 56.09)),
    (-13.752, 0.712, None),  # 5
    (-8.816, 0.211, (1.6397, 23.53)),
    (22.756, 0.209, None),
    (-3.511, 0.27, (2.0018, 19.32)),
    (-4.442, 0.183, None),
    (-2.586, 0.672, (1.713, 53.94)),  # 10
    (-1.083, 0.035, None),
    (32.719, 0.324, (1.5352, 56.09)),
    (4.326, 0.045, None),
    (1.988, 0.335, (1.6613, 20.37)),
    (1.03, 0.969, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -9.957e-03, 4.4911e-02, -2.7891e-02, -6.5531e-02, 7.7393e-02, 3.5271e-02, -5.0126e-02),
    3: (23.211, 6.3127e-02, -5.8302e-02, 5.0057e-02, -2.5997e-03, 0.0, 0.0, 0.0),
    4: (0.27023, 4.9552e-02, -1.3336e-01, 8.2404e-02, 4.1828e-02, -9.6103e-02, 1.069e-02, 2.8881e-02),
    5: (0.0, -4.6756e-02, 5.001e-02, -1.7456e-01, 1.6116e-01, 3.6286e-02, -1.7235e-01, 9.3133e-02),
    6: (0.0, -1.0402e-01, 2.2898e-02, -6.9714e-02, 3.5592e-02, 3.4744e-02, 4.6788e-02, -3.1777e-02),
    7: (0.0, -3.175e-02, 3.2316e-02, -3.1698e-02, 1.4085e-03, 7.5913e-03, 5.4508e-03, 5.6393e-03),
    8: (6.1046, -2.7159e-02, 3.5769e-02, 3.6179e-02, -1.6087e-02, -8.9625e-03, 7.4427e-04, 5.8219e-04),
    9: (1.5611, -7.4426e-02, 4.6945e-02, -1.1966e-02, 1.4878e-02, 2.9416e-03, -6.6792e-03, 4.3888e-04),
    10: (0.34907, -6.5905e-03, 1.8604e-02, -3.3347e-03, -2.0401e-03, -3.7181e-04, -2.2392e-04, 0.0),
    11: (-3.5928, -6.1716e-02, 3.1005e-02, -5.6279e-03, -4.041e-04, -2.4124e-04, 0.0, 0.0),
    12: (0.0, -2.199e-02, 3.883e-03, -7.2553e-05, -1.1308e-04, 2.7368e-05, -7.5387e-07, 3.4952e-08),
    13: (-27.487, -1.7586e-02, -2.0421e-03, 3.2805e-04, -1.1716e-04, 1.5691e-05, 9.1773e-07, 2.4954e-07),
    14: (-3.8803, -4.3303e-02, 4.688e-03, -1.5658e-04, 1.3174e-05, 2.3373e-06, -2.9678e-07, -1.9662e-08),
    15: (-4.7753, -3.0587e-02, 3.4776e-03, -2.9307e-05, -8.7887e-06, -3.4741e-08, -1.1786e-07, 1.1249e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
