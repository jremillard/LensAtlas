"""US11262540B2/embodiment-4: miniature camera lens, 8 elements, 5.11 mm, f/1.57. RayOptics 0.9.12.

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
EPD = 5.11 / 1.57
HALF_FIELD = 24.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.02, 0.914, (1.545, 56.1)),  # 1
    (4.71, 0.537, None),
    (0.0, -0.309, None),  # 3: stop
    (3.01, 0.441, (1.545, 56.1)),
    (13.493, 0.033, None),  # 5
    (4.232, 0.17, (1.669, 19.5)),
    (2.79, 0.224, None),
    (5.971, 0.288, (1.639, 23.5)),
    (2.575, 0.498, None),
    (5.17, 0.233, (1.634, 23.8)),  # 10
    (10.052, 0.213, None),
    (248.862, 0.394, (1.672, 18.8)),
    (70.673, 0.358, None),
    (1.376, 0.332, (1.544, 55.9)),
    (1.319, 0.439, None),  # 15
    (-3.198, 0.493, (1.688, 18.7)),
    (-42.623, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.093, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.34968, 1.1721e-03, 7.3647e-04, 1.0042e-03, -1.1053e-03, 4.0452e-04, -4.9171e-05, 0.0, 0.0, 0.0),
    2: (-2.0956, -1.2972e-03, -4.1381e-03, 2.1185e-03, -3.213e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.50721, 5.4549e-03, -1.1228e-02, 1.1629e-02, -3.4987e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-88.11, -3.5948e-02, 1.2482e-01, -1.3875e-01, 7.6075e-02, -2.163e-02, 2.5688e-03, 0.0, 0.0, 0.0),
    6: (-13.202, -1.2265e-01, 3.137e-01, -3.957e-01, 2.6774e-01, -9.2147e-02, 1.2722e-02, 0.0, 0.0, 0.0),
    7: (-7.1241, -4.7252e-02, 2.1096e-01, -2.686e-01, 1.8015e-01, -3.7392e-02, -1.4644e-03, 0.0, 0.0, 0.0),
    8: (-8.2316, -4.0957e-02, 1.2456e-01, -2.2457e-01, 2.3105e-01, -1.1076e-01, 2.1589e-02, 0.0, 0.0, 0.0),
    9: (1.5801, -4.9406e-02, 8.3163e-03, -2.017e-02, -1.2852e-02, 4.5849e-02, -3.9534e-02, 1.0442e-02, 0.0, 0.0),
    10: (1.554, -6.413e-02, -2.2198e-01, 5.8295e-01, -9.5006e-01, 8.3052e-01, -3.7594e-01, 6.8047e-02, 0.0, 0.0),
    11: (-65.852, -8.4105e-02, -5.2042e-02, 1.7177e-01, -1.9332e-01, 1.0183e-01, -1.9452e-02, -2.4035e-05, 0.0, 0.0),
    12: (-90.0, -9.7195e-02, 1.7255e-01, -9.5845e-02, 2.6121e-02, -3.174e-03, 5.2188e-05, 0.0, 0.0, 0.0),
    13: (-81.932, -1.8836e-01, 3.0782e-01, -2.5004e-01, 1.2825e-01, -4.0188e-02, 6.9832e-03, -5.2202e-04, 0.0, 0.0),
    14: (-5.2821, -2.3302e-01, 1.6306e-01, -1.4779e-01, 1.003e-01, -3.9799e-02, 8.3399e-03, -7.1097e-04, 0.0, 0.0),
    15: (-1.7111, -3.1245e-01, 2.841e-01, -2.2614e-01, 1.2843e-01, -4.8245e-02, 1.1107e-02, -1.4261e-03, 7.9558e-05, 0.0),
    16: (-45.299, -3.7587e-01, 6.821e-01, -6.3365e-01, 3.6597e-01, -1.3717e-01, 3.3029e-02, -4.8998e-03, 4.0727e-04, -1.4552e-05),
    17: (70.253, -4.82e-01, 7.044e-01, -5.7091e-01, 2.9805e-01, -1.0387e-01, 2.411e-02, -3.5971e-03, 3.1337e-04, -1.2129e-05),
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
