"""US11994747B2/example-9: miniature camera lens, 9 elements, 5.66 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.66 / 2
HALF_FIELD = 39.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.543, 0.681, (1.5443, 55.9)),  # 1: stop
    (21.809, 0.069, None),
    (4.848, 0.308, (1.6707, 19.2)),
    (3.12, 0.276, None),
    (9.177, 0.25, (1.6707, 19.2)),  # 5
    (7.993, 0.271, None),
    (34.805, 0.4, (1.5443, 55.9)),
    (-35.294, 0.058, None),
    (-23.138, 0.297, (1.5443, 55.9)),
    (11601.98, 0.302, None),  # 10
    (11.743, 0.503, (1.5443, 55.9)),
    (-11.986, 0.364, None),
    (-2.84, 0.315, (1.6707, 19.2)),
    (-3.097, 0.03, None),
    (4.674, 0.572, (1.5443, 55.9)),  # 15
    (10.403, 0.565, None),
    (-49.558, 0.822, (1.5443, 55.9)),
    (2.703, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.528, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2623, -5.254e-05, -1.981e-04, 6.098e-04, -5.456e-04, 2.191e-04, -9.993e-06, -1.247e-05),
    2: (0.0, -1.763e-02, 2.267e-02, -1.416e-02, 4.946e-03, -7.564e-04, -4.393e-05, 1.826e-05),
    3: (-18.12, -2.214e-02, 2.365e-02, -1.365e-02, 4.92e-03, -9.142e-04, 1.779e-04, -2.703e-05),
    4: (-11.66, 2.046e-02, -1.425e-02, 1.185e-02, -5.555e-03, 1.922e-03, -3.979e-04, 2.249e-04),
    5: (0.0, -4.648e-03, -1.729e-03, 1.374e-04, 1.324e-04, 6.71e-05, 1.067e-04, 1.363e-05),
    6: (0.0, -4.141e-03, -2.456e-04, 5.246e-04, 2.301e-04, 6.319e-05, 1.417e-06, -1.2e-05),
    7: (0.0, -2.05e-02, -9.789e-03, -6.377e-05, -5.77e-04, 2.48e-04, 1.324e-04, 5.591e-06),
    8: (0.0, -5.582e-03, -1.213e-02, -1.595e-03, 1.736e-04, 1.806e-04, 7.797e-05, -7.358e-05),
    9: (0.0, -1.553e-02, -2.465e-03, 1.647e-03, 1.05e-04, 4.78e-05, -9.053e-07, -2.889e-05),
    10: (0.0, -4.681e-02, 2.783e-04, 1.561e-03, 4.865e-04, 5.25e-05, -3.748e-05, 5.843e-06),
    11: (0.0, -3.991e-02, -1.715e-04, -2.561e-03, 2.754e-06, 3.199e-04, 4.159e-05, -1.716e-05),
    12: (0.0, -5.096e-02, 1.052e-02, -2.115e-03, -1.284e-03, 1.128e-03, -2.686e-04, 2.123e-05),
    13: (0.6523, -1.043e-02, 2.163e-02, -1.217e-02, 4.168e-03, -6.784e-04, 2.912e-05, 2.137e-06),
    14: (-4.42, -1.797e-02, 1.526e-02, -8.569e-03, 2.349e-03, -3.048e-04, 1.714e-05, -3.867e-07),
    15: (0.0, -2.018e-02, -9.813e-05, -1.255e-03, 3.262e-04, -5.54e-05, 5.482e-06, -2.301e-07),
    16: (0.0, -4.844e-03, -9.053e-04, -5.428e-04, 1.127e-04, -7.996e-06, -1.856e-08, 2.539e-08),
    17: (0.0, -6.872e-02, 1.529e-02, -1.782e-03, 1.446e-04, -8.474e-06, 3.134e-07, -5.346e-09),
    18: (-4.694, -4.45e-02, 1.154e-02, -2.091e-03, 2.371e-04, -1.594e-05, 5.788e-07, -8.713e-09),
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
