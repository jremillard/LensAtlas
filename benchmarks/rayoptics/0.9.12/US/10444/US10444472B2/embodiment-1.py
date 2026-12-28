"""US10444472B2/embodiment-1: miniature camera lens, 7 elements, 3.879 mm, f/2.15. RayOptics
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
EPD = 3.879 / 2.15
HALF_FIELD = 37.395

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.664, 0.24, (1.6713, 19.24)),
    (1.49, 0.1, None),
    (1.932, 0.558, (1.854, 40.38)),
    (10.844, 0.05, None),  # 5
    (9.308, 0.5, (1.5346, 56.07)),
    (-26.415, 0.66, None),
    (12.006, 0.329, (1.6509, 21.52)),
    (3.704, 0.149, None),
    (-6.285, 0.829, (1.713, 53.94)),  # 10
    (-1.288, 0.03, None),
    (-27.277, 0.304, (1.5352, 56.09)),
    (10.574, 0.03, None),
    (3.743, 0.295, (1.5352, 56.09)),
    (1.051, 0.669, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-16.247, -6.8063e-02, 2.8977e-02, -6.4648e-03, -2.1394e-02, 3.427e-02, -2.2842e-02, 6.233e-03),
    3: (-6.9869, -4.0426e-02, -1.6242e-02, 2.1313e-02, -3.4788e-03, -1.0087e-02, 1.0294e-02, -3.7188e-03),
    4: (-0.90403, -5.1129e-02, 3.2677e-02, -1.9131e-02, -1.0048e-03, 3.8194e-03, -2.6326e-03, -2.4091e-04),
    5: (0.0, -1.8986e-02, 9.2961e-03, -8.4464e-03, 1.8878e-03, -5.0921e-03, 8.8164e-04, 3.43e-04),
    6: (0.0, -1.1124e-02, 9.9884e-03, -1.2106e-03, 3.8284e-03, 8.2799e-05, 1.0367e-04, 0.0),
    7: (0.0, -2.2014e-03, 3.3406e-04, 1.1526e-04, 1.2968e-03, 0.0, 0.0, 0.0),
    8: (0.0, -1.4504e-01, 3.4701e-02, -3.2589e-02, 7.7084e-03, 1.4189e-03, -1.3186e-03, -6.7335e-04),
    9: (-41.038, -7.4198e-02, 1.0266e-02, 1.7357e-03, 3.5834e-04, 4.5333e-04, 2.7444e-05, -5.0209e-05),
    10: (-0.93028, -2.2955e-02, 3.0235e-02, -4.7577e-03, 4.175e-04, -1.289e-04, 2.9706e-05, -4.1035e-06),
    11: (-5.7642, -5.0759e-02, 3.1302e-02, -2.1556e-03, -3.0353e-04, 1.7652e-05, -6.7226e-07, 1.4361e-06),
    12: (0.0, -3.1321e-02, 6.8513e-03, -1.7931e-04, -6.9576e-05, -1.4043e-05, -6.3021e-06, 1.7997e-08),
    13: (0.22675, -1.0631e-02, -2.2961e-03, 2.2979e-04, -7.9558e-06, -6.0434e-06, -3.8684e-07, -9.4887e-08),
    14: (-8.9773, -2.4988e-02, 4.8359e-04, 2.2532e-04, 2.1595e-05, -2.0821e-07, -3.6327e-07, -5.3835e-09),
    15: (-5.7941, -3.1986e-02, 4.7533e-03, -3.3178e-04, -1.6886e-06, 1.7942e-06, -7.6077e-08, -4.3587e-09),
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
