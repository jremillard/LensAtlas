"""US11947081B2/embodiment-1: miniature camera lens, 9 elements, 3.95 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.95 / 1.9
HALF_FIELD = 36.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.325, None),  # 1: stop
    (1.689, 0.5, (1.5444, 55.82)),
    (-5.016, 0.11, None),
    (-2.916, 0.187, (1.5444, 55.82)),
    (-18.456, 0.036, None),  # 5
    (7.276, 0.2, (1.64, 23.54)),
    (2.662, 0.247, None),
    (5.25, 0.355, (1.5444, 55.82)),
    (92.103, 0.142, None),
    (-6.015, 0.2, (1.5444, 55.82)),  # 10
    (-6.704, 0.024, None),
    (-1176.728, 0.2, (1.5444, 55.82)),
    (46.347, 0.343, None),
    (-2.046, 0.2, (1.64, 23.54)),
    (-2.416, 0.012, None),  # 15
    (2.92, 0.829, (1.5444, 55.82)),
    (16.867, 0.531, None),
    (7.221, 0.252, (1.5346, 55.69)),
    (1.602, 0.25, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.103, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.035849, -4.4651e-03, 3.7782e-02, -1.5127e-01, 2.2085e-01, 1.3909e-01, -9.8339e-01, 1.4324e+00, -9.3365e-01, 2.3714e-01),
    3: (-283.57, -8.1305e-02, 7.5171e-01, -2.9749e+00, 7.5211e+00, -1.2453e+01, 1.3257e+01, -8.6082e+00, 3.034e+00, -4.2402e-01),
    4: (-116.38, -1.1708e-01, 1.5022e+00, -7.2415e+00, 2.1558e+01, -4.1672e+01, 5.2114e+01, -4.0553e+01, 1.78e+01, -3.3545e+00),
    5: (284.67, -5.9584e-02, 4.2785e-01, -1.9684e+00, 6.2291e+00, -1.326e+01, 1.8499e+01, -1.6218e+01, 8.0597e+00, -1.7173e+00),
    6: (-118.9, -2.2261e-01, 9.6947e-01, -3.2906e+00, 8.6735e+00, -1.6194e+01, 2.0543e+01, -1.6906e+01, 8.1245e+00, -1.7191e+00),
    7: (-12.724, 9.8959e-02, 6.9065e-02, -7.5857e-01, 3.0271e+00, -7.0399e+00, 1.0626e+01, -1.012e+01, 5.4802e+00, -1.2713e+00),
    8: (1.7977, -2.6312e-03, 6.6852e-03, -6.3348e-01, 2.1217e+00, -4.3171e+00, 5.6295e+00, -4.3734e+00, 1.7742e+00, -2.6339e-01),
    9: (-700.0, -2.2901e-02, 2.0399e-01, -9.8113e-01, 2.4976e+00, -4.8981e+00, 6.4261e+00, -4.9992e+00, 2.0367e+00, -3.266e-01),
    10: (26.633, -5.1751e-02, 4.5247e-01, -1.4685e+00, 3.5993e+00, -6.6597e+00, 7.9317e+00, -5.4592e+00, 1.9093e+00, -2.5235e-01),
    11: (-261.84, -9.637e-02, 4.3258e-01, -2.025e+00, 5.588e+00, -9.8363e+00, 1.0732e+01, -6.9431e+00, 2.4314e+00, -3.5476e-01),
    12: (-1500.0, -4.7293e-02, 1.728e-01, -1.3725e+00, 3.8683e+00, -6.562e+00, 6.8191e+00, -4.1959e+00, 1.4094e+00, -2.0003e-01),
    13: (505.78, -1.7862e-01, 3.8236e-01, -9.264e-01, 1.5439e+00, -1.874e+00, 1.614e+00, -8.9708e-01, 2.8032e-01, -3.6943e-02),
    14: (0.22259, -1.4269e-02, 2.3641e-01, -4.0458e-01, 3.6891e-01, -1.4874e-01, 5.1948e-03, 1.3496e-02, -2.9975e-03, 4.4007e-05),
    15: (-3.2887, -7.0233e-02, 8.1853e-02, -4.5052e-02, -2.112e-02, 7.808e-02, -6.8293e-02, 2.9351e-02, -6.4798e-03, 5.8744e-04),
    16: (-19.444, 4.1358e-03, -1.4434e-01, 2.2443e-01, -2.269e-01, 1.5903e-01, -7.801e-02, 2.5314e-02, -4.8575e-03, 4.1402e-04),
    17: (-500.78, 6.6362e-02, -1.2771e-01, 1.0248e-01, -5.3467e-02, 1.9207e-02, -4.6208e-03, 6.9791e-04, -5.9941e-05, 2.2688e-06),
    18: (3.8211, -2.8221e-01, 1.8089e-01, -9.8337e-02, 4.5455e-02, -1.4138e-02, 2.7141e-03, -3.0917e-04, 1.9222e-05, -5.0373e-07),
    19: (-4.8627, -1.9705e-01, 1.4783e-01, -8.1073e-02, 3.1005e-02, -7.9982e-03, 1.351e-03, -1.4246e-04, 8.4828e-06, -2.1734e-07),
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
