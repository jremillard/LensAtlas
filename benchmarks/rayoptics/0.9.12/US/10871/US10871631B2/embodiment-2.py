"""US10871631B2/embodiment-2: miniature camera lens, 6 elements, 4.074 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.074 / 2.2
HALF_FIELD = 43.905

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (2.002, 0.426, (1.5449, 55.93)),
    (6.648, 0.04, None),
    (3.381, 0.215, (1.8929, 20.36)),
    (3.012, 0.33, None),  # 5
    (-4.326, 0.21, (1.6713, 19.24)),
    (-14.526, 0.126, None),
    (6.628, 0.456, (1.5352, 56.09)),
    (-23.172, 0.73, None),
    (22.996, 0.747, (1.5352, 56.09)),  # 10
    (-1.706, 0.757, None),
    (-1.707, 0.25, (1.5352, 56.09)),
    (4.202, 0.222, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.35959, 5.8553e-03, 4.9426e-03, -1.4296e-02, 1.4296e-02, 1.2446e-03, -8.8724e-03, 5.8724e-03),
    3: (-118.84, -9.7387e-03, -8.1507e-03, 2.2224e-02, 1.1213e-02, -1.8549e-03, -1.1623e-02, 5.71e-03),
    4: (-12.287, -3.7835e-02, -1.048e-02, 2.7718e-02, 1.6438e-02, -4.8133e-03, -8.7924e-03, 8.1334e-04),
    5: (-0.041755, -4.7719e-02, -2.9751e-02, 1.4336e-02, 1.4433e-02, -1.4002e-03, -8.2967e-03, 4.6377e-03),
    6: (13.497, 1.9511e-03, -5.8921e-05, -6.4982e-03, -4.6271e-04, -1.8414e-03, 1.4126e-03, 1.2852e-02),
    7: (99.961, -3.0536e-02, 5.5038e-02, 1.4691e-02, -1.372e-02, -2.4348e-04, -3.5545e-04, 1.5811e-03),
    8: (-17.204, -1.0648e-01, 4.4296e-02, 7.0933e-04, -8.0387e-04, -1.2265e-04, -3.3205e-04, 1.5595e-05),
    9: (220.77, -6.4993e-02, 3.4679e-04, -5.7681e-03, 4.2344e-03, 5.3494e-05, -1.7856e-04, 1.6716e-04),
    10: (28.246, -3.5248e-02, 1.2026e-02, -3.2427e-03, -5.0019e-05, 6.6526e-05, 1.9633e-05, -3.4637e-06),
    11: (-0.62761, 2.6062e-02, 5.8044e-03, -6.472e-04, 2.4318e-04, -3.5408e-05, -6.1599e-06, 1.115e-06),
    12: (-3.2766, -2.3952e-02, 5.8656e-03, 1.4891e-04, -6.7414e-05, -5.8699e-06, 1.5349e-06, -7.4835e-08),
    13: (0.42715, -3.5092e-02, 3.4044e-03, -1.5979e-04, 8.4655e-06, -5.9756e-06, 8.2846e-07, -3.3656e-08),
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
