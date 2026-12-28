"""US11815662B2/embodiment-5: miniature camera lens, 9 elements, 9.25 mm, f/1.74. RayOptics 0.9.12.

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
EPD = 9.25 / 1.74
HALF_FIELD = 39.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.978, None),  # 1: stop
    (4.251, 1.219, (1.544, 55.9)),
    (36.298, 0.112, None),
    (8.553, 0.337, (1.639, 23.5)),
    (5.106, 0.815, None),  # 5
    (-65.308, 0.3, (1.544, 55.9)),
    (9.486, 0.1, None),
    (7.972, 0.911, (1.544, 55.9)),
    (-19.164, 0.101, None),
    (-23.228, 0.47, (1.566, 37.4)),  # 10
    (-22.258, 1.0, None),
    (-53.795, 0.687, (1.566, 37.4)),
    (-26.404, 0.428, None),
    (-5.606, 0.38, (1.639, 23.5)),
    (-8.626, 0.05, None),  # 15
    (5.11, 1.05, (1.544, 55.9)),
    (18.015, 1.3, None),
    (18.363, 1.26, (1.566, 37.4)),
    (3.72, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),  # 20
    (0.0, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.21753, 3.4688e-04, -1.0096e-04, 4.8171e-05, -8.6253e-06, 8.58e-07, -3.9732e-08, 0.0, 0.0, 0.0),
    3: (33.963, -6.7836e-03, 2.4689e-03, -4.6869e-04, 5.0631e-05, -2.7902e-06, 5.5131e-08, 0.0, 0.0, 0.0),
    4: (-39.311, -8.9838e-03, 2.8428e-03, -4.767e-04, 5.1858e-05, -2.8903e-06, 6.1627e-08, 0.0, 0.0, 0.0),
    5: (-18.03, 6.5099e-03, -1.482e-03, 4.7424e-04, -7.1404e-05, 6.3127e-06, -1.7109e-07, 0.0, 0.0, 0.0),
    6: (-90.0, 2.0872e-04, -2.2005e-04, 1.7151e-05, -6.035e-06, 5.9591e-07, -5.6553e-09, 0.0, 0.0, 0.0),
    7: (-74.888, -5.1024e-04, 1.4365e-05, 2.5753e-06, -3.2141e-07, -2.3413e-07, -8.6015e-18, 0.0, 0.0, 0.0),
    8: (-46.433, -2.0662e-03, -1.3942e-04, 2.8264e-06, 9.3718e-08, -5.1636e-08, -3.6874e-18, 0.0, 0.0, 0.0),
    9: (38.663, -1.8071e-03, -7.4255e-05, -9.7731e-06, 1.021e-08, 1.3332e-07, 9.7318e-19, 0.0, 0.0, 0.0),
    10: (57.062, -7.2605e-04, -9.4804e-05, 1.6825e-06, -4.5281e-07, -6.9463e-08, -8.0125e-09, 0.0, 0.0, 0.0),
    11: (-3.8132, -1.4956e-03, -1.5585e-04, -1.8124e-06, -1.1343e-06, -6.4304e-09, -3.7158e-09, 0.0, 0.0, 0.0),
    12: (24.407, -3.6336e-03, -8.5206e-05, -2.4447e-05, 7.7747e-07, 6.6231e-09, 1.0338e-09, 0.0, 0.0, 0.0),
    13: (51.454, -1.2452e-02, 3.3066e-03, -1.4446e-03, 3.6391e-04, -5.2706e-05, 4.4797e-06, -2.1098e-07, 4.284e-09, 0.0),
    14: (1.1342, -7.0823e-03, 5.4096e-03, -1.9539e-03, 4.2475e-04, -5.3528e-05, 3.8864e-06, -1.5239e-07, 2.5014e-09, 0.0),
    15: (-9.0908, -1.0934e-02, 3.4871e-03, -7.0608e-04, 9.935e-05, -8.9661e-06, 4.8115e-07, -1.3935e-08, 1.6787e-10, 0.0),
    16: (-8.9456, 4.3055e-03, -1.3337e-03, 2.1085e-04, -3.0517e-05, 3.0388e-06, -1.883e-07, 6.8704e-09, -1.3439e-10, 1.0867e-12),
    17: (-0.72234, 1.1639e-02, -2.6013e-03, 3.3236e-04, -3.2701e-05, 2.3056e-06, -1.092e-07, 3.243e-09, -5.4247e-11, 3.8997e-13),
    18: (1.0379, -1.383e-02, 7.4961e-04, -3.7471e-06, -1.7566e-06, 9.9298e-08, -2.1682e-09, 9.2434e-12, 3.4037e-13, -3.8575e-15),
    19: (-1.2073, -1.5934e-02, 1.4729e-03, -1.0519e-04, 5.415e-06, -1.9598e-07, 4.8724e-09, -7.8913e-11, 7.4321e-13, -3.0584e-15),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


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
