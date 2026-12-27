"""US10663695B2/example-5: miniature camera lens, 6 elements, 3.93 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 3.93 / 1.7
HALF_FIELD = 38.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4898, None),  # 1: stop
    (1.5081, 0.6956, (1.497, 81.56)),
    (4.4484, 0.025, None),
    (2.3172, 0.2862, (1.661, 20.37)),
    (2.165, 0.4495, None),  # 5
    (27.6538, 0.22, (1.661, 20.37)),
    (11.2028, 0.0488, None),
    (-4.7203, 1.0714, (1.535, 55.66)),
    (-1.4352, 0.0341, None),
    (7.6514, 0.3502, (1.614, 25.58)),  # 10
    (4.1444, 0.2653, None),
    (7.2357, 0.3938, (1.535, 55.66)),
    (1.4161, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.372, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.320831e-02, 2.013111e-01, -4.827703e-01, 6.662979e-01, -5.281275e-01, 2.242762e-01, -4.082081e-02),
    3: (0.0, -2.553746e-01, 7.794711e-01, -1.620662e+00, 2.199911e+00, -1.859366e+00, 8.731784e-01, -1.718792e-01),
    4: (0.0, -2.541814e-01, 8.289962e-01, -1.941274e+00, 2.963705e+00, -2.752774e+00, 1.394164e+00, -2.808483e-01),
    5: (0.0, -2.873361e-02, 1.195416e-01, -2.887159e-01, 3.675267e-01, -5.155795e-02, -3.546526e-01, 2.582897e-01),
    6: (0.0, -7.606895e-02, -8.194382e-01, 2.891252e+00, -6.755415e+00, 8.881318e+00, -6.594661e+00, 2.194995e+00),
    7: (0.0, -1.463918e-01, 1.057962e-01, -6.56524e-01, 1.409561e+00, -1.639228e+00, 9.663928e-01, -2.033226e-01),
    8: (0.0, 1.984946e-02, -9.55005e-02, 2.228116e-01, -1.723669e-01, 6.275359e-02, -1.016701e-02, 1.307597e-04),
    9: (-6.665829, -2.395451e-01, 2.123476e-01, -2.065946e-01, 1.829152e-01, -8.603633e-02, 1.958032e-02, -1.812259e-03),
    10: (-1.0, 2.098548e-02, -2.836738e-01, 2.858493e-01, -1.616862e-01, 4.699812e-02, -5.725752e-03, 1.528488e-04),
    11: (-1.0, -3.91925e-03, -2.193413e-01, 2.122612e-01, -1.100322e-01, 3.383471e-02, -5.737454e-03, 4.102837e-04),
    12: (0.0, -4.968877e-01, 3.614903e-01, -1.306396e-01, 2.749315e-02, -3.414733e-03, 2.329653e-04, -6.761688e-06),
    13: (-9.684518, -2.352121e-01, 1.551896e-01, -5.62132e-02, 1.172827e-02, -1.410254e-03, 9.187881e-05, -2.540851e-06),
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
