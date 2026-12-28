"""US12366736B2/example-11: wide-angle lens, 6 elements, 1.76 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.76 / 2.2
HALF_FIELD = 60.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-12.9986, 0.2999, (1.535, 55.69)),  # 1
    (1.5213, 0.61, None),
    (2.1776, 0.9304, (1.614, 25.59)),
    (2.6161, 0.0619, None),
    (0.0, -0.036, None),  # 5: stop
    (1.9805, 0.6484, (1.535, 55.69)),
    (-1.9004, 0.1531, None),
    (-82.8973, 0.2451, (1.639, 23.52)),
    (3.7032, 0.146, None),
    (-12.0659, 1.0063, (1.535, 55.69)),  # 10
    (-0.6867, 0.025, None),
    (2.552, 0.4463, (1.614, 25.59)),
    (0.7055, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.6527, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 3.01272e-01, -3.912817e-01, 3.946466e-01, -2.880373e-01, 1.458996e-01, -4.941762e-02, 1.057702e-02, -1.284174e-03, 6.710149e-05),
    2: (-1.042786, 3.890696e-01, -1.522072e-01, -1.148292e+00, 4.762078e+00, -9.748612e+00, 1.185125e+01, -8.585469e+00, 3.368291e+00, -5.418642e-01),
    3: (-2.445653, -6.546607e-03, -2.26296e-01, 1.357831e+00, -5.197556e+00, 1.184059e+01, -1.643053e+01, 1.347029e+01, -5.937875e+00, 1.0796e+00),
    4: (20.67694, -4.984817e-01, 6.506655e+00, -1.275221e+02, 1.577302e+03, -1.253131e+04, 6.36117e+04, -2.004744e+05, 3.578065e+05, -2.776456e+05),
    6: (0.0, -5.770316e-01, 1.114434e+01, -1.995091e+02, 2.227456e+03, -1.565111e+04, 6.901395e+04, -1.851566e+05, 2.757231e+05, -1.747463e+05),
    7: (5.287496, -2.478731e-01, 1.071598e-01, -2.278442e+00, 2.300186e+01, -1.249733e+02, 3.908987e+02, -7.310491e+02, 7.669402e+02, -3.501553e+02),
    8: (0.0, -5.51796e-01, -7.493839e-01, 9.528033e+00, -5.65685e+01, 2.087302e+02, -4.923798e+02, 7.1163e+02, -5.743257e+02, 1.969638e+02),
    9: (0.0, -3.204942e-01, 4.489366e-02, 1.425826e+00, -4.440507e+00, 7.72809e+00, -8.587287e+00, 6.040575e+00, -2.44546e+00, 4.305496e-01),
    10: (0.0, -2.856842e-02, 1.07263e-01, -4.682513e-01, 1.471584e+00, -2.65142e+00, 2.715727e+00, -1.56257e+00, 4.721374e-01, -5.847632e-02),
    11: (-4.36405, -3.449526e-01, 8.74811e-01, -2.086883e+00, 3.614565e+00, -4.24927e+00, 3.301159e+00, -1.62322e+00, 4.55934e-01, -5.521997e-02),
    12: (-1.1115, -8.860498e-02, -4.858869e-02, 1.121399e-01, -1.198794e-01, 8.112066e-02, -3.585908e-02, 9.870453e-03, -1.518327e-03, 9.916019e-05),
    13: (-5.670703, -3.082183e-02, -1.576943e-02, 2.202832e-02, -1.37541e-02, 5.236622e-03, -1.272403e-03, 1.912808e-04, -1.61543e-05, 5.832024e-07),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
