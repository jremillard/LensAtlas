"""US11815662B2/embodiment-2: miniature camera lens, 9 elements, 6.73 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 6.73 / 1.7
HALF_FIELD = 41.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.66, None),  # 1: stop
    (3.16, 0.96, (1.545, 56.1)),
    (15.84, 0.129, None),
    (6.735, 0.35, (1.669, 19.5)),
    (4.421, 0.563, None),  # 5
    (15.664, 0.3, (1.669, 19.5)),
    (16.391, 0.222, None),
    (279.473, 0.688, (1.544, 56)),
    (-8.078, 0.12, None),
    (-6.149, 0.577, (1.544, 56)),  # 10
    (-4.582, 0.096, None),
    (-3.716, 0.45, (1.639, 23.5)),
    (-9.234, 0.054, None),
    (3.765, 0.499, (1.639, 23.5)),
    (3.198, -0.277, None),  # 15
    (0.0, 0.595, None),
    (3.235, 0.713, (1.566, 37.4)),
    (-174.672, 0.946, None),
    (-8.056, 0.65, (1.566, 37.4)),
    (3.994, 0.615, None),  # 20
    (0.0, 0.26, (1.517, 64.2)),
    (0.0, 0.247, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.32418, 1.1545e-03, 1.7339e-03, -1.8723e-03, 1.1374e-03, -3.7259e-04, 6.2019e-05, -4.3449e-06, 0.0, 0.0),
    3: (-27.375, -1.2833e-02, 1.0984e-02, -6.0055e-03, 2.2972e-03, -6.1139e-04, 9.6153e-05, -6.5695e-06, 0.0, 0.0),
    4: (1.6368, -2.499e-02, 1.6726e-02, -7.796e-03, 2.7019e-03, -6.6525e-04, 1.0316e-04, -6.3836e-06, 0.0, 0.0),
    5: (3.1739, -1.9627e-02, 8.2923e-03, -3.0528e-03, 5.6467e-04, -8.4457e-05, 8.492e-06, -4.6766e-07, 0.0, 0.0),
    6: (64.579, -2.323e-02, -3.1887e-03, 3.0364e-03, -1.6855e-03, 3.8283e-04, -3.9731e-05, 0.0, 0.0, 0.0),
    7: (26.914, -1.9936e-02, -4.5662e-03, 3.1932e-03, -1.012e-03, 2.0809e-04, -1.4484e-05, 0.0, 0.0, 0.0),
    8: (-99.0, -4.9445e-03, -4.9888e-03, 1.3506e-03, -2.6175e-04, 1.2737e-04, -2.5628e-05, 1.6375e-06, -9.2553e-10, -2.633e-10),
    9: (5.0781, -1.0998e-03, -4.8868e-04, -2.0702e-05, 2.8513e-06, 8.0274e-07, 1.1786e-07, 0.0, 0.0, 0.0),
    10: (1.6186, -7.7615e-04, 1.6672e-05, -1.4169e-06, 5.2675e-07, -3.6949e-08, -1.7149e-08, 0.0, 0.0, 0.0),
    11: (-3.5282, -1.2291e-02, 2.736e-03, -2.1827e-03, 2.9765e-04, 1.0403e-04, -2.895e-05, 2.0022e-06, 2.5499e-10, 6.496e-11),
    12: (-14.037, -2.1006e-02, 3.5518e-03, 1.9269e-03, -2.3962e-03, 1.0243e-03, -2.2058e-04, 2.6092e-05, -1.637e-06, 4.2981e-08),
    13: (-25.316, -1.631e-03, -6.598e-03, 2.2146e-03, -2.5422e-04, -1.9133e-05, 6.882e-06, -1.6737e-07, -5.9072e-08, 3.637e-09),
    14: (0.034019, -3.6985e-02, 2.2219e-02, -1.1691e-02, 3.6535e-03, -7.5033e-04, 1.0369e-04, -9.508e-06, 5.2257e-07, -1.2771e-08),
    15: (-1.2745, -6.4926e-02, 3.6566e-02, -1.4401e-02, 3.4908e-03, -5.384e-04, 5.2782e-05, -3.171e-06, 1.0624e-07, -1.52e-09),
    17: (-0.60876, -2.1753e-02, 7.7519e-04, -3.7123e-05, -1.7072e-04, 5.0856e-05, -6.2642e-06, 4.0035e-07, -1.3199e-08, 1.784e-10),
    18: (-99.0, 3.7535e-02, -1.4497e-02, 2.6502e-03, -3.3109e-04, 2.9898e-05, -1.8488e-06, 7.1441e-08, -1.5092e-09, 1.2943e-11),
    19: (-49.654, -2.6915e-02, 2.0536e-03, 2.1739e-04, -4.3162e-05, 2.9094e-06, -9.6041e-08, 1.3378e-09, 3.0177e-12, -1.9877e-13),
    20: (-0.82203, -3.2745e-02, 4.7546e-03, -5.3208e-04, 4.1969e-05, -2.2794e-06, 8.3428e-08, -1.9674e-09, 2.7142e-11, -1.6805e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 17, 9: 19}  # number: front surface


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
