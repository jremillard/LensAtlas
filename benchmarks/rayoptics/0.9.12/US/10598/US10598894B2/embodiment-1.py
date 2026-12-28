"""US10598894B2/embodiment-1: miniature camera lens, 7 elements, 3.921 mm, f/2.05. RayOptics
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
EPD = 3.921 / 2.05
HALF_FIELD = 37.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (3.3832, 0.18, (1.6713, 19.24)),
    (2.324, 0.14, None),
    (3.2576, 0.611, (1.5445, 55.99)),
    (-12.888, 0.03, None),  # 5
    (3.1255, 0.304, (1.6713, 19.24)),
    (3.2407, 0.533, None),
    (12.3878, 0.475, (1.6713, 19.24)),
    (4.7123, 0.351, None),
    (-8.3171, 1.049, (1.729, 54.04)),  # 10
    (-1.1212, 0.02, None),
    (7.9536, 0.343, (1.5352, 56.12)),
    (4.4076, 0.1, None),
    (5.6476, 0.184, (1.5352, 56.12)),
    (1.0117, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.67, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.399, -3.0212e-02, 1.865e-03, 6.52e-03, 2.7576e-03, -4.1883e-03, 1.8198e-03, 0.0),
    3: (-3.0505, -1.9147e-02, -4.8288e-03, 1.4741e-02, 5.2156e-03, -1.37e-02, 7.1197e-03, 0.0),
    4: (-8.4676, -2.2716e-02, -3.2337e-02, -2.5799e-02, 2.1289e-03, 1.8655e-02, -2.3011e-02, 0.0),
    5: (122.07, -8.472e-02, -1.9228e-02, -3.8167e-03, 5.6327e-03, -8.1108e-05, -7.7359e-03, 2.6304e-03),
    6: (0.0, -7.3056e-03, 7.528e-03, 7.5707e-03, -4.5392e-03, -1.0475e-04, 2.0127e-04, -2.4206e-04),
    7: (0.0, 7.86e-03, 9.1251e-03, 3.7904e-03, -6.7545e-04, -2.5297e-03, 9.769e-04, -8.9036e-04),
    8: (-92.314, -1.1501e-01, -9.6159e-03, -1.3127e-02, 8.2812e-03, 7.1439e-03, 1.2336e-03, -2.3542e-03),
    9: (8.1397, -7.3166e-02, -4.9944e-03, 4.8893e-05, -1.0099e-03, 2.0556e-04, 0.0, 0.0),
    10: (11.666, -2.0685e-03, 1.765e-02, -7.7576e-03, -1.0254e-04, 3.6242e-04, 0.0, 0.0),
    11: (-4.0769, -6.7079e-02, 2.0556e-02, -2.3132e-03, 2.8991e-04, 0.0, 0.0, 0.0),
    12: (8.151, -2.092e-02, 1.8442e-03, 1.3245e-04, -4.5482e-05, 0.0, 0.0, 0.0),
    13: (-1.2864, -2.3072e-03, -1.0592e-04, -9.719e-06, -4.6404e-07, 0.0, 0.0, 0.0),
    14: (-0.49572, 6.7752e-04, -1.5351e-04, -2.6261e-06, 6.1462e-07, 0.0, 0.0, 0.0),
    15: (-5.3509, -1.0169e-02, 1.973e-03, -2.1355e-04, 8.1561e-06, 0.0, 0.0, 0.0),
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
