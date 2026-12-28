"""US10437010B2/embodiment-2: miniature camera lens, 7 elements, 3.865 mm, f/2.18. RayOptics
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
EPD = 3.865 / 2.18
HALF_FIELD = 37.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1: stop
    (-8.681, 0.23, (1.6613, 20.37)),
    (-18.418, 0.025, None),
    (2.049, 0.689, (1.5352, 56.09)),
    (-11.189, 0.415, None),  # 5
    (12.185, 0.22, (1.6397, 23.53)),
    (4.517, 0.25, None),
    (-9.432, 0.274, (1.6509, 21.52)),
    (-24.37, 0.379, None),
    (-1.933, 0.5, (1.8208, 42.71)),  # 10
    (-1.179, 0.03, None),
    (8.754, 0.638, (1.8513, 40.1)),
    (6.386, 0.05, None),
    (2.396, 0.306, (1.6713, 19.24)),
    (1.131, 0.83, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.4831e-03, 4.3345e-03, 9.4001e-04, -5.0084e-02, 5.5413e-02, 6.1995e-04, -1.526e-02),
    3: (0.0, 2.0849e-02, -4.6384e-02, 2.9869e-02, -1.2922e-02, 8.6287e-03, 3.4979e-03, -5.892e-03),
    4: (-0.17999, 2.0653e-02, -7.6971e-02, 7.4277e-02, -4.4121e-02, -5.1209e-03, 1.4302e-02, -7.7456e-03),
    5: (0.0, -5.7598e-02, 1.0499e-02, -1.8655e-02, -3.4884e-03, 1.1256e-02, -7.5386e-03, 5.1416e-05),
    6: (0.0, -1.0948e-01, -4.0344e-02, 5.1283e-02, -3.577e-03, 5.9802e-03, 7.3601e-05, -1.387e-03),
    7: (0.0, -2.9228e-02, -7.6554e-03, 2.1561e-02, -5.9561e-05, -5.0656e-03, 3.8293e-05, 2.7288e-03),
    8: (0.0, -1.6118e-02, 4.9676e-02, 4.3511e-03, -2.0909e-02, 3.6283e-03, 1.5212e-03, -2.3464e-04),
    9: (0.0, -5.9267e-02, 3.5987e-02, -1.0782e-02, 9.3246e-03, -2.2686e-03, -7.368e-04, 2.2123e-04),
    10: (0.0, 2.5845e-02, 1.5309e-02, -4.6238e-03, -7.7001e-05, 7.2021e-04, -2.1761e-04, -2.2526e-05),
    11: (-3.4471, -6.1231e-02, 4.129e-02, -3.8673e-03, -5.1577e-04, -1.9711e-04, 2.8618e-05, 6.6704e-06),
    12: (4.2182, -1.3997e-03, -1.1735e-03, -5.2843e-05, 1.5553e-05, -7.5767e-07, -2.1782e-07, 8.8817e-09),
    13: (-2.5488, -1.1528e-02, -1.1689e-03, 1.89e-04, -9.3774e-05, 7.9549e-06, 1.7028e-06, -2.4015e-07),
    14: (-4.7398, -4.1781e-02, 4.5073e-03, -1.9334e-04, 1.7696e-05, 1.779e-06, -2.2284e-07, -3.3983e-08),
    15: (-5.193, -3.0562e-02, 3.8249e-03, -1.1648e-05, -1.6783e-05, 7.3832e-07, 9.6633e-08, -2.1131e-08),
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
