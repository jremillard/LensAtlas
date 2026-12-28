"""US11262540B2/embodiment-1: miniature camera lens, 8 elements, 5.72 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.72 / 1.55
HALF_FIELD = 22.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.932, 0.958, (1.545, 56.1)),  # 1
    (3.79, 0.04, None),
    (3.425, 0.717, (1.545, 56.1)),
    (-21.105, -0.02, None),
    (0.0, 0.06, None),  # 5: stop
    (6.311, 0.16, (1.669, 19.5)),
    (2.843, 0.296, None),
    (5.526, 0.244, (1.639, 23.5)),
    (2.717, 0.462, None),
    (6.328, 0.165, (1.65, 21.5)),  # 10
    (8.735, 0.268, None),
    (-31.526, 0.339, (1.672, 18.8)),
    (-12.017, 0.476, None),
    (2.034, 0.195, (1.544, 55.9)),
    (1.57, 0.45, None),  # 15
    (-3.788, 0.368, (1.688, 18.7)),
    (-60.027, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.048, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (-0.29818, -1.3398e-04, 6.7041e-03, -6.8806e-03, 3.5068e-03, -8.1799e-04, 6.4288e-05, 0.0, 0.0),
    2: (-0.21159, 1.9575e-02, -4.2606e-02, 3.536e-02, -1.4054e-02, 2.6735e-03, -1.93e-04, 0.0, 0.0),
    3: (0.19516, 2.2307e-02, -4.6342e-02, 3.7358e-02, -1.4188e-02, 2.5169e-03, -1.7231e-04, 0.0, 0.0),
    4: (90.0, -7.135e-03, 2.2191e-02, -1.7351e-02, 7.1729e-03, -1.6202e-03, 1.535e-04, 0.0, 0.0),
    6: (-15.515, -1.0608e-01, 1.8304e-01, -1.7393e-01, 9.9062e-02, -2.8945e-02, 3.4512e-03, 0.0, 0.0),
    7: (-7.7859, -7.4307e-02, 2.4706e-01, -2.6206e-01, 1.6566e-01, -5.5348e-02, 1.2167e-02, 0.0, 0.0),
    8: (-6.175, -3.8548e-02, 1.2033e-01, -1.1681e-01, 2.1499e-02, 3.3097e-02, -1.3689e-02, 0.0, 0.0),
    9: (1.5329, -9.4467e-02, 1.586e-01, -1.9405e-01, 7.1861e-03, 1.4223e-01, -1.0679e-01, 2.4002e-02, 0.0),
    10: (-26.403, -6.2958e-02, -1.8085e-01, 3.5816e-01, -5.6492e-01, 4.7251e-01, -2.0462e-01, 3.6694e-02, 0.0),
    11: (-9.4358, -6.0453e-02, -6.7026e-02, 1.4773e-01, -1.8999e-01, 1.5808e-01, -6.3406e-02, 9.3902e-03, 0.0),
    12: (47.871, -1.751e-02, -5.7394e-02, 1.5074e-01, -1.0806e-01, 3.6239e-02, -5.6969e-03, 2.9652e-04, 0.0),
    13: (22.295, -5.4373e-02, 1.6055e-02, 1.1166e-02, 1.1721e-03, -3.4809e-03, 9.5901e-04, -8.8434e-05, 0.0),
    14: (-6.6696, -2.0747e-01, 1.5432e-02, -4.1439e-02, 8.1875e-02, -5.0008e-02, 1.4026e-02, -1.77e-03, 7.1084e-05),
    15: (-1.97, -2.4561e-01, 1.1142e-01, -2.7705e-02, -1.3161e-03, 1.4485e-03, 3.8338e-04, -2.425e-04, 2.8498e-05),
    16: (-62.564, -3.3748e-01, 5.464e-01, -4.1852e-01, 1.8359e-01, -4.8465e-02, 7.5566e-03, -6.3422e-04, 2.1805e-05),
    17: (90.0, -3.7607e-01, 4.3917e-01, -2.682e-01, 9.4698e-02, -1.9049e-02, 1.9194e-03, -5.1294e-05, -3.3209e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
