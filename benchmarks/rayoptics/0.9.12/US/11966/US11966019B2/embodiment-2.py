"""US11966019B2/embodiment-2: miniature camera lens, 8 elements, 8.131 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.131 / 2.4
HALF_FIELD = 20.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3, None),  # 1: stop
    (2.891, 0.895, (1.5444, 55.82)),
    (-33.411, 0.476, None),
    (7.107, 0.586, (1.661, 20.53)),
    (4.003, 0.205, None),  # 5
    (38.671, 0.436, (1.5444, 55.82)),
    (-11.227, 0.293, None),
    (-4.557, 0.334, (1.64, 23.54)),
    (15.246, 1.196, None),
    (7.792, 0.433, (1.5661, 37.71)),  # 10
    (12.148, 0.484, None),
    (10.266, 0.302, (1.5444, 55.82)),
    (14.64, 0.1, None),
    (31.271, 0.997, (1.661, 20.53)),
    (-7.169, 0.05, None),  # 15
    (3.27, 0.308, (1.5346, 55.69)),
    (1.642, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.909, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.32366, 9.7116e-04, -1.1553e-04, 6.8623e-05, -5.6745e-05, -5.1026e-05, 6.654e-05, -3.45e-05, 8.4659e-06, -8.6956e-07),
    3: (-98.748, 1.195e-03, 5.6594e-04, -7.4808e-04, 4.1099e-04, -1.9878e-04, 7.2459e-05, -2.0789e-05, 3.8083e-06, -3.6304e-07),
    4: (-31.744, -3.784e-04, 1.738e-03, -1.9376e-03, 2.0631e-03, -1.607e-03, 1.1232e-03, -5.3985e-04, 1.4185e-04, -1.4991e-05),
    5: (-11.361, -5.4425e-04, 4.4967e-03, -4.8742e-03, 4.8402e-05, 3.6059e-03, -3.9229e-03, 3.8324e-03, -2.3066e-03, 5.2294e-04),
    6: (99.0, -2.798e-03, 1.5165e-02, -1.9809e-02, 1.7819e-02, -2.1433e-02, 2.3202e-02, -1.3284e-02, 3.1414e-03, -1.4554e-04),
    7: (34.51, -5.7719e-03, 1.8912e-02, -2.7871e-02, 2.9887e-02, -3.7192e-02, 4.1871e-02, -2.8866e-02, 1.0203e-02, -1.4234e-03),
    8: (0.67446, -1.0299e-02, 2.303e-02, -3.3223e-02, 2.6408e-02, -1.628e-02, 1.4511e-02, -1.1865e-02, 5.1258e-03, -8.5661e-04),
    9: (97.587, 5.8871e-03, 1.4695e-02, -2.1425e-02, 1.8671e-02, -1.119e-02, 5.9461e-03, -3.0363e-03, 1.0671e-03, -1.6643e-04),
    10: (-80.031, 8.4963e-03, -2.2329e-02, 2.1441e-02, -1.3653e-02, 4.4314e-03, -2.8568e-04, -3.0672e-04, 1.0327e-04, -1.0328e-05),
    11: (-98.999, 1.5244e-03, -3.8712e-02, 3.4709e-02, -1.6275e-02, 2.7098e-03, 8.8304e-04, -5.595e-04, 1.1481e-04, -8.5455e-06),
    12: (-99.0, 8.6636e-02, -1.1541e-01, 5.6562e-02, -1.8737e-02, 6.7475e-03, -3.0726e-03, 9.8682e-04, -1.6614e-04, 1.1206e-05),
    13: (-99.0, 1.1725e-01, -1.2714e-01, 5.547e-02, -7.7542e-03, -3.888e-03, 2.1618e-03, -4.574e-04, 4.6209e-05, -1.8217e-06),
    14: (97.504, 3.0589e-02, -4.4874e-02, 3.4276e-02, -1.6128e-02, 4.5003e-03, -7.0558e-04, 5.0375e-05, 1.5105e-08, -1.3191e-07),
    15: (-6.1296, 2.9196e-02, -5.0969e-02, 4.1761e-02, -2.0494e-02, 6.2635e-03, -1.2091e-03, 1.4347e-04, -9.5747e-06, 2.7603e-07),
    16: (-25.915, -7.3196e-02, 3.4677e-03, 1.6657e-02, -9.3776e-03, 2.5168e-03, -3.8616e-04, 3.4681e-05, -1.7035e-06, 3.5465e-08),
    17: (-7.3168, -7.048e-02, 2.7848e-02, -7.9515e-03, 1.9943e-03, -4.5739e-04, 7.9482e-05, -8.7485e-06, 5.2893e-07, -1.3327e-08),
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
