"""US10295786B1/embodiment-1: miniature camera lens, 7 elements, 3.959 mm, f/2.05. RayOptics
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
EPD = 3.959 / 2.05
HALF_FIELD = 37.495

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.71, 0.18, (1.76, 29.23)),
    (2.203, 0.102, None),
    (3.107, 0.585, (1.5445, 55.99)),
    (-12.396, 0.03, None),  # 5
    (3.962, 0.261, (1.6713, 19.24)),
    (3.605, 0.369, None),
    (12.4, 0.529, (1.6713, 19.24)),
    (4.858, 0.391, None),
    (-9.586, 1.049, (1.5352, 56.12)),  # 10
    (-1.131, 0.02, None),
    (9.801, 0.556, (1.8052, 25.46)),
    (6.827, 0.1, None),
    (6.183, 0.503, (1.5388, 56.07)),
    (1.267, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.217, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0951, -2.1154e-02, -7.9163e-03, -1.4899e-03, 1.8115e-03, -1.4259e-03, -4.4826e-04, 0.0),
    3: (-0.47972, -1.936e-03, -5.0679e-03, 1.3642e-02, 5.2565e-03, -9.7943e-03, 8.8402e-03, 0.0),
    4: (-4.9642, -8.4862e-03, -5.9665e-03, -1.0235e-02, 4.2407e-03, 8.3148e-03, -1.1514e-02, 0.0),
    5: (131.17, -6.9254e-02, -9.45e-04, -1.4486e-02, -1.0307e-03, 2.0421e-03, -4.0228e-03, 2.2023e-04),
    6: (0.0, -2.886e-03, -1.0755e-04, 3.795e-03, -8.2413e-03, -2.8466e-03, 5.4318e-04, 1.5334e-03),
    7: (0.0, -7.3959e-03, 6.3664e-03, -1.8485e-03, -1.8585e-03, -2.9267e-03, 1.7064e-04, 7.2205e-04),
    8: (74.079, -1.1101e-01, -7.6725e-03, -5.718e-03, 1.061e-02, 6.5521e-03, 2.8354e-04, -2.1986e-03),
    9: (8.5575, -7.5256e-02, -4.6563e-03, -2.3566e-04, -3.5527e-04, 6.5541e-04, 0.0, 0.0),
    10: (31.748, -4.8715e-03, 1.2933e-02, -8.9714e-03, -3.5543e-06, 5.4929e-04, 0.0, 0.0),
    11: (-3.0717, -6.1851e-02, 2.0858e-02, -2.384e-03, 2.6816e-04, 0.0, 0.0, 0.0),
    12: (16.101, -1.5499e-02, 1.5706e-03, -2.4796e-05, -4.7884e-05, 0.0, 0.0, 0.0),
    13: (-9.1701, -3.236e-03, -6.1463e-05, -6.9271e-06, -3.5781e-06, 0.0, 0.0, 0.0),
    14: (-0.44943, -1.3056e-04, -2.4749e-04, -6.4346e-06, 2.8664e-06, 0.0, 0.0, 0.0),
    15: (-5.3893, -8.7689e-03, 2.0615e-03, -2.1116e-04, 7.4932e-06, 0.0, 0.0, 0.0),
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
