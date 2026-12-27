"""US11428906B2/embodiment-1: miniature camera lens, 7 elements, 6.693 mm, f/1.78. RayOptics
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
EPD = 6.693 / 1.78
HALF_FIELD = 41.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.606, None),  # 1: stop
    (2.74, 0.888, (1.545, 55.81)),
    (9.126, 0.199, None),
    (8.459, 0.586, (1.67, 19.39)),
    (4.612, 0.452, None),  # 5
    (17.504, 0.269, (1.67, 19.39)),
    (11.802, 0.137, None),
    (17.27, 0.734, (1.545, 55.81)),
    (-22.799, 0.761, None),
    (5.379, 0.4, (1.5661, 37.71)),  # 10
    (4.302, 0.321, None),
    (2.609, 0.428, (1.545, 55.81)),
    (6.396, 1.159, None),
    (-8.227, 0.51, (1.5346, 55.69)),
    (4.297, 0.305, None),  # 15
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.534, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0012462, -4.7624e-04, 1.173e-03, -4.6409e-03, 6.9602e-03, -5.71e-03, 2.7262e-03, -7.6254e-04, 1.1574e-04, -7.4041e-06),
    3: (-0.056429, -1.5281e-02, 7.164e-03, -7.7222e-03, 7.9022e-03, -5.3403e-03, 2.2585e-03, -5.8495e-04, 8.5135e-05, -5.3757e-06),
    4: (0.49051, -1.9024e-02, 1.1536e-02, -1.2282e-02, 1.5153e-02, -1.1903e-02, 5.7345e-03, -1.6552e-03, 2.6395e-04, -1.793e-05),
    5: (0.11074, -7.0098e-03, 1.4526e-02, -2.5304e-02, 4.0638e-02, -4.0543e-02, 2.5014e-02, -9.2835e-03, 1.899e-03, -1.6393e-04),
    6: (-9.8326, -2.2087e-02, 1.7757e-03, -4.4591e-03, 8.0431e-03, -9.6392e-03, 6.4133e-03, -2.4332e-03, 4.9773e-04, -4.1711e-05),
    7: (-2.132, -3.1251e-02, 5.714e-03, 5.8687e-04, -3.6378e-03, 2.2102e-03, -4.1695e-04, -1.2587e-04, 7.5679e-05, -1.0073e-05),
    8: (1.9333, -2.9925e-02, 1.462e-02, -1.7523e-02, 1.6909e-02, -1.0954e-02, 4.4901e-03, -1.1232e-03, 1.5862e-04, -9.7469e-06),
    9: (-0.62094, -2.178e-02, 5.0385e-04, 4.3501e-03, -6.5198e-03, 4.4769e-03, -1.7563e-03, 4.0139e-04, -4.9937e-05, 2.6136e-06),
    10: (0.072797, -5.2305e-02, 3.4702e-02, -2.074e-02, 8.8757e-03, -2.7104e-03, 5.5369e-04, -7.128e-05, 5.1948e-06, -1.6178e-07),
    11: (0.0092622, -8.926e-02, 4.0851e-02, -1.5028e-02, 4.0216e-03, -7.7999e-04, 1.0121e-04, -7.9368e-06, 3.3007e-07, -5.3998e-09),
    12: (-1.2004, -7.2264e-03, -7.5828e-03, 2.431e-03, -1.1116e-03, 3.5308e-04, -6.5994e-05, 7.0559e-06, -3.9632e-07, 9.0342e-09),
    13: (-0.0029151, 4.7761e-02, -2.2592e-02, 3.4823e-03, -1.2283e-04, -4.7162e-05, 8.8604e-06, -7.0285e-07, 2.7306e-08, -4.2417e-10),
    14: (-0.015496, -4.5027e-02, 9.4867e-03, -1.1742e-03, 1.2117e-04, -9.9367e-06, 5.6441e-07, -2.0069e-08, 3.983e-10, -3.3576e-12),
    15: (-0.4002, -5.297e-02, 1.1485e-02, -2.0117e-03, 2.3909e-04, -1.8042e-05, 8.2624e-07, -2.1392e-08, 2.6611e-10, -9.4457e-13),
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
