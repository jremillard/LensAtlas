"""US10663695B2/example-4: miniature camera lens, 6 elements, 3.91 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 3.91 / 1.7
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.33, None),  # 1: stop
    (1.636, 0.7606, (1.544, 55.86)),
    (6.7713, 0.025, None),
    (5.3935, 0.21, (1.661, 20.37)),
    (3.7807, 0.4354, None),  # 5
    (-42.5885, 0.4772, (1.661, 20.37)),
    (129.059, 0.0587, None),
    (-4.0201, 0.9046, (1.535, 55.66)),
    (-1.3487, 0.02, None),
    (4.5977, 0.35, (1.614, 25.58)),  # 10
    (2.2123, 0.3249, None),
    (2.8962, 0.39, (1.535, 55.66)),
    (1.2921, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4163, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 1.314854e-02, -5.682942e-02, 1.668851e-01, -2.76891e-01, 2.53355e-01, -1.210188e-01, 2.075327e-02),
    3: (0.0, -3.613569e-01, 9.936721e-01, -1.719659e+00, 1.936687e+00, -1.431532e+00, 6.183792e-01, -1.159321e-01),
    4: (0.0, -3.794969e-01, 1.061752e+00, -1.787632e+00, 2.023345e+00, -1.497351e+00, 6.517456e-01, -1.166212e-01),
    5: (0.0, -6.410773e-02, 6.27226e-02, 4.529589e-01, -1.589295e+00, 2.427362e+00, -1.837758e+00, 5.702602e-01),
    6: (0.0, -1.534905e-01, 1.877188e-01, -8.541968e-01, 1.720304e+00, -2.069428e+00, 1.281047e+00, -3.099234e-01),
    7: (0.0, -2.125438e-01, 4.551382e-01, -7.959582e-01, 7.045416e-01, -2.88478e-01, 2.111336e-02, 1.435418e-02),
    8: (0.0, -1.864116e-01, 7.268569e-01, -1.330793e+00, 1.427642e+00, -8.730578e-01, 2.810034e-01, -3.692293e-02),
    9: (-5.181441, -9.314452e-02, 7.195772e-03, 3.639762e-02, -2.514733e-02, 1.758129e-02, -7.665171e-03, 1.18004e-03),
    10: (-1.0, 4.740399e-02, -2.529879e-01, 2.237765e-01, -1.255168e-01, 4.510762e-02, -1.041374e-02, 1.181161e-03),
    11: (-1.0, -6.428117e-02, -7.909205e-02, 7.115787e-02, -3.013285e-02, 7.182004e-03, -9.062191e-04, 4.703129e-05),
    12: (0.0, -3.972425e-01, 2.148717e-01, -6.237913e-02, 1.10373e-02, -1.210867e-03, 7.666617e-05, -2.182116e-06),
    13: (-6.33031, -1.925412e-01, 1.003552e-01, -3.115335e-02, 5.97858e-03, -7.004774e-04, 4.682143e-05, -1.390026e-06),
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
