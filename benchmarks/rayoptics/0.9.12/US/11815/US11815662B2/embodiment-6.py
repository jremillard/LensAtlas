"""US11815662B2/embodiment-6: miniature camera lens, 9 elements, 9.48 mm, f/1.67. RayOptics 0.9.12.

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
EPD = 9.48 / 1.67
HALF_FIELD = 38.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.081, None),  # 1: stop
    (4.405, 1.3, (1.544, 55.9)),
    (33.349, 0.133, None),
    (7.573, 0.407, (1.639, 23.5)),
    (4.831, 0.738, None),  # 5
    (31.703, 0.32, (1.544, 55.9)),
    (10.046, 0.16, None),
    (9.861, 0.856, (1.544, 55.9)),
    (-28.379, 0.08, None),
    (-31.53, 0.547, (1.566, 37.4)),  # 10
    (-117.932, 0.596, None),
    (-279.191, 1.23, (1.566, 37.4)),
    (-26.726, 0.442, None),
    (-5.603, 0.5, (1.66, 20.4)),
    (-7.465, 0.05, None),  # 15
    (5.692, 1.05, (1.544, 55.9)),
    (15.915, 1.38, None),
    (22.475, 1.3, (1.566, 37.4)),
    (3.965, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),  # 20
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.18686, 3.486e-04, -1.2897e-04, 4.7388e-05, -8.5091e-06, 8.3586e-07, -3.3597e-08, 0.0, 0.0, 0.0),
    3: (17.099, -6.8746e-03, 2.4852e-03, -4.6795e-04, 5.0545e-05, -2.7962e-06, 5.5947e-08, 0.0, 0.0, 0.0),
    4: (-28.761, -8.7853e-03, 2.8242e-03, -4.8057e-04, 5.1192e-05, -2.8687e-06, 5.924e-08, 0.0, 0.0, 0.0),
    5: (-15.759, 6.2545e-03, -1.5359e-03, 4.6897e-04, -7.1661e-05, 6.1113e-06, -1.8224e-07, 0.0, 0.0, 0.0),
    6: (89.974, -6.6857e-04, -1.6019e-04, 2.3716e-05, -6.5029e-06, 6.0824e-07, -1.4667e-08, 0.0, 0.0, 0.0),
    7: (-54.177, 1.7188e-04, 2.4152e-05, 2.2968e-07, -1.9985e-07, -1.1786e-07, -4.3355e-09, 0.0, 0.0, 0.0),
    8: (-53.886, -1.6556e-03, -8.924e-05, 5.3423e-06, 2.7954e-07, -9.1627e-08, 1.4422e-09, 0.0, 0.0, 0.0),
    9: (75.908, -1.8641e-03, -4.7065e-05, -5.6889e-06, -1.861e-08, 4.4751e-08, -2.8985e-09, 0.0, 0.0, 0.0),
    10: (21.102, 2.6046e-04, -2.2045e-04, -8.5282e-06, 1.3107e-05, -2.5766e-06, 2.0805e-07, -7.3503e-09, 0.0, 0.0),
    11: (43.885, -1.1505e-03, -5.9374e-04, 1.1425e-04, -1.8017e-05, 1.4616e-06, -5.4703e-08, -1.394e-10, 0.0, 0.0),
    12: (-90.0, -4.2584e-03, -2.3604e-04, -4.6708e-05, 1.8278e-05, -4.4774e-06, 4.9086e-07, -1.9198e-08, 0.0, 0.0),
    13: (49.813, -1.0351e-02, 1.5933e-03, -3.4624e-04, 2.9511e-06, 1.4548e-05, -2.9647e-06, 2.7393e-07, -1.2636e-08, 2.3627e-10),
    14: (1.0695, -6.7903e-03, 5.0763e-03, -1.5986e-03, 2.7131e-04, -2.1855e-05, 3.202e-07, 7.3724e-08, -5.0506e-09, 1.0247e-10),
    15: (-12.624, -8.0058e-03, 2.4929e-03, -5.989e-04, 9.48e-05, -8.9707e-06, 4.9233e-07, -1.4861e-08, 2.1037e-10, -7.7848e-13),
    16: (-8.9368, 6.0862e-03, -2.2875e-03, 4.5505e-04, -6.4246e-05, 5.787e-06, -3.2234e-07, 1.0668e-08, -1.9141e-10, 1.4334e-12),
    17: (1.9348, 7.5362e-03, -1.8606e-03, 2.7432e-04, -3.1692e-05, 2.4783e-06, -1.2405e-07, 3.7919e-09, -6.4598e-11, 4.7205e-13),
    18: (4.675, -1.3901e-02, 8.178e-04, -9.2288e-06, -2.1285e-06, 1.6027e-07, -5.1712e-09, 8.2267e-11, -5.5765e-13, 6.2085e-16),
    19: (-0.94778, -1.5348e-02, 1.3692e-03, -9.5586e-05, 4.7439e-06, -1.6494e-07, 3.9459e-09, -6.1667e-11, 5.6215e-13, -2.2458e-15),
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
