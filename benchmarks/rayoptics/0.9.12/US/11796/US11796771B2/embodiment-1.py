"""US11796771B2/embodiment-1: miniature camera lens, 9 elements, 5.098 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 5.098 / 2.2
HALF_FIELD = 39.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.008, None),  # 1: stop
    (66.439, 0.296, (1.5444, 55.82)),
    (6.004, 0.072, None),
    (3.25, 0.386, (1.67, 19.39)),
    (6.129, 0.173, None),  # 5
    (7.171, 0.583, (1.5346, 55.69)),
    (-4.813, 0.033, None),
    (-5.223, 0.574, (1.661, 20.53)),
    (-268.691, 0.27, None),
    (-14.889, 0.503, (1.5444, 55.82)),  # 10
    (-8.539, 0.05, None),
    (16.408, 0.33, (1.661, 20.53)),
    (18.939, 0.873, None),
    (-2.322, 0.708, (1.5346, 55.69)),
    (-1.103, 0.035, None),  # 15
    (2.2, 0.425, (1.5661, 37.71)),
    (0.965, 0.126, None),
    (1.615, 0.65, (1.5444, 55.82)),
    (1.68, 1.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (24.75, 2.1422e-02, -1.4402e-02, 5.7142e-02, -1.695e-01, 2.6975e-01, -2.6146e-01, 1.5332e-01, -5.008e-02, 6.9969e-03),
    3: (-99.0, -4.7881e-02, 1.7374e-01, -4.8513e-01, 1.0612e+00, -1.7088e+00, 1.8102e+00, -1.1779e+00, 4.2558e-01, -6.5253e-02),
    4: (3.5788, -1.4725e-01, 1.3967e-01, -1.633e-01, 1.4095e-01, -1.297e-01, 1.4081e-01, -1.1117e-01, 4.8146e-02, -8.5526e-03),
    5: (-99.0, -2.0815e-02, -2.0843e-02, -4.0264e-02, 2.1092e-01, -4.1593e-01, 4.7588e-01, -3.1431e-01, 1.1131e-01, -1.6428e-02),
    6: (-54.986, -2.3523e-02, -3.3346e-02, 3.6104e-02, -9.6555e-02, 1.0942e-01, -5.6119e-02, 1.0888e-02, 0.0, 0.0),
    7: (7.439, -8.8344e-02, 3.769e-03, 7.5676e-02, -1.2077e-01, 9.6805e-02, -4.085e-02, 7.1505e-03, 0.0, 0.0),
    8: (6.6379, -1.0108e-01, 3.3659e-02, 1.4305e-02, 1.1857e-02, -5.9119e-02, 7.021e-02, -4.4466e-02, 1.5054e-02, -2.1268e-03),
    9: (-99.0, -3.0461e-02, -1.7593e-02, 1.5913e-02, -3.5244e-03, -2.4023e-03, 1.4399e-03, -2.2317e-04, 0.0, 0.0),
    10: (20.568, 2.6023e-02, -3.5048e-02, 3.9347e-03, 8.8869e-03, -5.2513e-03, 1.3621e-03, -1.5068e-04, 0.0, 0.0),
    11: (19.474, -2.6242e-02, 6.3879e-02, -7.3941e-02, 3.9821e-02, -1.2504e-02, 2.2043e-03, -1.6319e-04, 0.0, 0.0),
    12: (58.642, -6.4216e-02, 2.547e-02, -1.4062e-02, 6.984e-03, -9.6537e-03, 8.2846e-03, -3.6547e-03, 8.148e-04, -7.1983e-05),
    13: (98.898, -2.9026e-02, -1.8562e-02, 2.0141e-02, -9.6423e-03, 9.0232e-04, 1.2568e-03, -6.31e-04, 1.2471e-04, -9.1918e-06),
    14: (-14.513, -4.5116e-02, 1.151e-02, -3.3256e-03, 9.2064e-04, -1.0426e-04, 0.0, 0.0, 0.0, 0.0),
    15: (-5.2043, -8.2081e-02, 3.8754e-02, -1.2525e-02, 2.5774e-03, -2.0822e-04, 0.0, 0.0, 0.0, 0.0),
    16: (-2.4135, -1.2351e-01, 9.0136e-02, -4.0935e-02, 1.201e-02, -2.3491e-03, 3.028e-04, -2.4529e-05, 1.128e-06, -2.2452e-08),
    17: (-5.1199, -2.0718e-02, 1.0928e-02, -3.5284e-03, 2.8161e-04, 1.0775e-04, -3.4037e-05, 4.2103e-06, -2.4816e-07, 5.7268e-09),
    18: (-3.4716, 3.6156e-02, -3.4612e-02, 1.4331e-02, -3.8772e-03, 7.1753e-04, -8.9257e-05, 7.032e-06, -3.133e-07, 5.9731e-09),
    19: (-1.0115, -3.4342e-02, -2.1934e-03, 2.1045e-03, -4.5343e-04, 5.3217e-05, -3.8208e-06, 1.6885e-07, -4.2571e-09, 4.7114e-11),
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
