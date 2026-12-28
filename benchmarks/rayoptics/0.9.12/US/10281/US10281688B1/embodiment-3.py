"""US10281688B1/embodiment-3: miniature camera lens, 7 elements, 3.884 mm, f/2.16. RayOptics
0.9.12.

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
EPD = 3.884 / 2.16
HALF_FIELD = 37.375

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.742, 0.24, (1.6355, 23.97)),
    (1.364, 0.04, None),
    (1.988, 0.53, (1.5352, 56.09)),
    (19.761, 0.04, None),  # 5
    (18.23, 0.303, (1.5352, 56.09)),
    (-6.729, 0.176, None),
    (1.825, 0.305, (1.882, 37.22)),
    (2.077, 1.164, None),
    (-2.915, 0.377, (1.5352, 56.09)),  # 10
    (-1.582, 0.03, None),
    (14.631, 0.884, (1.5352, 56.09)),
    (8.767, 0.09, None),
    (1.977, 0.32, (2.0018, 19.32)),
    (1.268, 0.398, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-17.786, -8.5511e-02, -1.4302e-03, 2.9456e-02, -2.6773e-02, 1.286e-03, 3.4137e-03, 4.236e-03),
    3: (-5.5272, -7.6288e-02, -2.3231e-02, 3.3023e-02, -2.8343e-03, -8.6837e-03, 2.2383e-03, 1.2268e-02),
    4: (0.29842, -1.5132e-01, 6.5394e-02, -4.951e-03, -1.2596e-02, 2.1237e-03, 5.1754e-03, 7.0053e-03),
    5: (0.0, -1.0406e-01, 4.2183e-02, -6.4437e-04, -1.3077e-02, -1.7375e-02, -3.86e-03, 1.2921e-02),
    6: (0.0, 2.8637e-06, -4.8569e-03, -6.962e-03, -1.7776e-02, 0.0, 0.0, 0.0),
    7: (0.0, -3.0545e-03, 5.2658e-02, -2.146e-02, -1.3573e-02, 3.5493e-03, 5.5843e-03, -4.6292e-03),
    8: (0.49009, -1.0901e-01, 3.2705e-02, -1.6535e-02, 3.2966e-03, -2.1163e-03, 1.395e-03, -1.6978e-03),
    9: (0.32384, -7.967e-02, -2.2892e-03, 2.5621e-03, 2.3113e-03, -2.5953e-03, -2.2068e-03, 4.1263e-04),
    10: (3.1281, 3.3365e-02, 8.5566e-03, -3.7992e-03, -6.8401e-04, 6.1664e-05, -7.3533e-06, -3.8542e-05),
    11: (-3.1191, -1.3032e-02, 3.2062e-02, -5.322e-03, -6.001e-04, 1.2522e-04, 3.4484e-05, 2.084e-05),
    12: (25.032, -7.2663e-03, 1.9036e-03, 1.5878e-04, 1.6781e-05, -3.129e-05, 4.2339e-06, -1.1129e-07),
    13: (12.335, -5.0799e-03, -6.6846e-03, 3.1739e-04, 1.4786e-06, 1.3905e-06, -1.0477e-06, 1.8586e-07),
    14: (-12.764, -4.0389e-02, 4.1087e-04, 8.1364e-05, 1.9337e-07, -1.4541e-06, 1.0105e-07, 1.392e-07),
    15: (-6.0833, -4.3567e-02, 5.8361e-03, -3.5144e-04, -5.9803e-06, 1.1721e-06, 3.3162e-08, -2.2473e-09),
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
