"""US10520706B2/embodiment-1: miniature camera lens, 6 elements, 3.781 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.781 / 2.1
HALF_FIELD = 38.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.2035, 0.23, (1.6713, 19.24)),
    (1.7126, 0.03, None),
    (1.6751, 0.6, (1.5445, 55.99)),
    (-15.7147, 0.549, None),  # 5
    (-12.5043, 0.28, (1.6713, 19.24)),
    (27.2801, 0.256, None),
    (-2.4122, 0.695, (1.5449, 55.93)),
    (-1.831, 0.03, None),
    (5.4003, 0.485, (1.713, 53.87)),  # 10
    (-9.3741, 0.65, None),
    (-1.7914, 0.23, (1.5352, 56.09)),
    (4.4162, 0.149, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.5667, -5.3831e-02, -1.8752e-02, -2.5389e-03, -9.9289e-02, 2.3842e-01, -2.3742e-01, 8.944e-02),
    3: (-4.2859, -1.8384e-02, 2.006e-02, -2.454e-01, 3.8185e-01, -3.5024e-01, 1.7535e-01, -3.2173e-02),
    4: (-5.2762, 1.0774e-01, 1.9705e-02, -1.2148e-01, 1.6837e-01, -7.2334e-02, -1.2339e-02, 1.3137e-02),
    5: (-105.9, -3.0131e-02, 8.253e-03, 1.0733e-01, -1.9725e-01, 3.0324e-01, -2.6004e-01, 7.9441e-02),
    6: (44.649, -1.9563e-01, -3.6368e-03, 7.7628e-02, -3.879e-02, -1.6583e-02, 5.1431e-02, -4.3956e-02),
    7: (71.142, -1.331e-01, 1.4959e-02, 1.9789e-02, 5.5829e-03, 2.1522e-03, -5.725e-03, 5.9336e-04),
    8: (2.8792, 1.0535e-01, -6.1543e-02, 1.4838e-02, 7.0705e-03, -2.8394e-03, -2.8135e-03, 3.6333e-03),
    9: (-4.2769, -7.4036e-02, 2.4e-02, -5.0115e-03, -2.3526e-03, -7.0237e-04, 9.0909e-05, 3.1224e-04),
    10: (3.2669, -5.089e-02, 5.4739e-03, -3.669e-03, -7.8098e-04, 1.7406e-04, 8.7826e-05, -1.1894e-05),
    11: (21.465, 3.4914e-03, -1.0905e-02, 1.6529e-04, 2.3567e-04, 3.5665e-05, 5.8132e-06, 9.6779e-08),
    12: (-4.2343, -6.3155e-02, 7.6818e-03, 1.4122e-03, -6.3708e-05, -2.9032e-05, -3.7683e-06, 1.1331e-06),
    13: (-2.8971, -5.7036e-02, 1.3694e-02, -1.7383e-03, 2.0809e-05, 7.9437e-06, 4.9378e-07, -1.1144e-07),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
