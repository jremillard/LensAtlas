"""US11885933B2/embodiment-3: miniature camera lens, 9 elements, 7.461 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.461 / 2
HALF_FIELD = 38.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.547, None),  # 1: stop
    (3.234, 0.4, (1.5444, 55.82)),
    (3.564, 0.045, None),
    (3.364, 0.473, (1.5661, 37.71)),
    (-38.072, 0.045, None),  # 5
    (7.755, 0.232, (1.67, 19.39)),
    (3.223, 1.278, None),
    (-16.587, 0.93, (1.5438, 56.03)),
    (-6.104, 0.045, None),
    (29.897, 0.33, (1.661, 20.53)),  # 10
    (8.339, 0.05, None),
    (6.901, 0.33, (1.67, 19.39)),
    (9.751, 0.72, None),
    (4.231, 0.504, (1.5346, 55.69)),
    (7.451, 1.076, None),  # 15
    (-69.803, 1.174, (1.5346, 55.69)),
    (-12.368, 0.131, None),
    (59.978, 0.46, (1.5444, 55.82)),
    (2.863, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.311, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.13623, -2.4085e-03, 9.2705e-04, -9.1492e-04, 7.8694e-04, -5.2216e-04, 2.2852e-04, -6.1859e-05, 9.3025e-06, -5.9422e-07),
    3: (-9.7584, -3.2916e-03, 6.1614e-04, -4.9937e-03, 3.6466e-03, -1.3483e-03, 2.8915e-04, -3.7085e-05, 3.152e-06, -1.9481e-07),
    4: (-7.9792, 1.0976e-03, -5.3057e-04, -6.1816e-03, 3.5303e-03, -1.152e-03, 2.4435e-04, -2.3883e-05, -8.4617e-07, 2.4244e-07),
    5: (-15.483, 2.0102e-02, -1.528e-02, 7.3167e-03, -3.2876e-03, 1.1453e-03, -2.9068e-04, 5.6e-05, -7.6673e-06, 5.2125e-07),
    6: (14.041, -7.9681e-03, 5.356e-03, -4.4719e-03, 5.8106e-03, -4.3016e-03, 1.8576e-03, -4.8799e-04, 7.2335e-05, -4.674e-06),
    7: (1.6763, -2.739e-02, 1.9074e-02, -1.4232e-02, 1.1068e-02, -6.9853e-03, 3.0138e-03, -8.309e-04, 1.3098e-04, -9.0757e-06),
    8: (-56.226, -1.018e-02, -1.6576e-03, 2.2348e-03, -2.3261e-03, 1.5241e-03, -6.1776e-04, 1.5154e-04, -2.0557e-05, 1.182e-06),
    9: (-25.233, -3.2236e-02, 1.1887e-02, -7.2422e-03, 3.2815e-03, -1.1075e-03, 2.7178e-04, -4.6075e-05, 4.7572e-06, -2.2525e-07),
    10: (99.0, -1.9534e-02, 1.246e-03, 1.1008e-04, -5.4581e-04, 3.0785e-04, -9.2589e-05, 1.6186e-05, -1.6024e-06, 6.8641e-08),
    11: (-28.224, -1.6738e-02, -7.4048e-03, 4.695e-03, -1.6957e-03, 4.1972e-04, -7.2181e-05, 8.1769e-06, -5.6425e-07, 1.8467e-08),
    12: (-57.785, -8.4526e-04, -8.3972e-04, 1.7098e-03, -8.8718e-04, 2.3813e-04, -3.7736e-05, 3.5513e-06, -1.8383e-07, 4.0342e-09),
    13: (-99.0, -7.6744e-03, 9.5052e-03, -2.9163e-03, 3.7348e-04, 2.05e-06, -7.232e-06, 9.819e-07, -5.8417e-08, 1.3712e-09),
    14: (0.28057, -1.6506e-02, 5.9406e-03, -2.6077e-03, 6.7106e-04, -1.2552e-04, 1.7206e-05, -1.6282e-06, 9.2321e-08, -2.3346e-09),
    15: (-5.1769, -1.5443e-03, 4.2367e-03, -2.1278e-03, 4.7984e-04, -6.7784e-05, 6.4454e-06, -4.1285e-07, 1.6238e-08, -2.9073e-10),
    16: (-99.0, -1.1875e-02, 3.9905e-03, -1.5866e-03, 3.0839e-04, -3.4596e-05, 2.3257e-06, -8.6972e-08, 1.4895e-09, -6.1365e-12),
    17: (-32.558, 1.4361e-02, -1.6142e-03, -2.0178e-04, 8.7358e-05, -1.3677e-05, 1.1586e-06, -5.4724e-08, 1.3513e-09, -1.3591e-11),
    18: (74.186, -1.8341e-02, 4.5594e-03, -4.4828e-04, 7.9438e-06, 1.8422e-06, -1.5988e-07, 5.7807e-09, -1.0119e-10, 7.0291e-13),
    19: (-0.77589, -4.547e-02, 8.8073e-03, -1.2965e-03, 1.3015e-04, -8.6091e-06, 3.6482e-07, -9.4768e-09, 1.3695e-10, -8.4187e-13),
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
