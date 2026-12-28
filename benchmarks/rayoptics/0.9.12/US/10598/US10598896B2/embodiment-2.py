"""US10598896B2/embodiment-2: miniature camera lens, 6 elements, 3.805 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.805 / 2.1
HALF_FIELD = 38.185

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.108, 0.25, (1.6355, 23.97)),
    (1.443, 0.047, None),
    (1.446, 0.628, (1.5445, 55.99)),
    (-17.578, 0.685, None),  # 5
    (-5.22, 0.474, (1.9229, 20.88)),
    (17.911, 0.154, None),
    (-2.532, 0.396, (1.8014, 45.45)),
    (-1.728, 0.03, None),
    (4.114, 0.739, (1.5352, 56.09)),  # 10
    (-4.269, 0.639, None),
    (-1.77, 0.25, (1.5352, 56.09)),
    (5.992, 0.17, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.968, 9.3808e-03, -3.0378e-02, -3.2041e-02, 2.9995e-02, 2.622e-02, -6.305e-02, 3.0784e-02),
    3: (-5.3889, -8.1703e-03, -1.9135e-02, -6.535e-02, 8.5908e-02, -5.0698e-02, 9.8894e-03, 4.0056e-03),
    4: (-4.2841, 4.6478e-02, 1.8395e-02, -3.1253e-02, 2.7789e-02, -6.1784e-03, 9.399e-04, -1.7254e-03),
    5: (0.0, -2.5535e-02, 1.1397e-02, 2.2754e-02, -4.4005e-02, 3.7982e-02, -1.6825e-02, 1.0861e-03),
    6: (0.0, -1.7965e-01, 8.7346e-03, 5.1853e-02, -7.6896e-02, 5e-03, 6.6483e-02, -3.6337e-02),
    7: (0.0, -1.5776e-01, 5.7907e-02, -1.6183e-02, 2.6298e-03, 3.3272e-03, -9.9965e-04, 2.4196e-05),
    8: (1.7334, 4.6096e-02, -9.7224e-03, 2.0065e-02, 1.3106e-03, -2.2238e-03, -4.4222e-04, 3.2958e-04),
    9: (-2.8918, -3.2738e-02, 1.6e-02, 6.1291e-03, -1.007e-03, 5.8342e-05, 2.3793e-04, -1.0993e-04),
    10: (0.0, -3.55e-02, 2.5124e-03, 1.3814e-03, -1.7651e-04, -6.1597e-05, 9.6867e-07, 7.9087e-07),
    11: (0.0, 2.2883e-03, 4.9603e-03, 2.4206e-04, -1.1817e-04, -3.6545e-05, -1.9305e-06, 9.7277e-07),
    12: (-2.6383, -2.773e-02, 5.6939e-03, 5.354e-04, -1.004e-04, -1.2395e-05, -1.0702e-06, 6.5125e-07),
    13: (0.22294, -2.6558e-02, 2.2143e-03, -3.3428e-05, -1.1168e-05, -2.9712e-06, 3.9112e-08, 4.6597e-08),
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
