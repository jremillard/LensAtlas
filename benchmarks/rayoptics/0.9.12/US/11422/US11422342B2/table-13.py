"""US11422342B2/table-13: miniature camera lens, 6 elements, 3.367 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.367 / 1.8
HALF_FIELD = 42.485

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.295, None),  # 1: stop
    (1.554, 0.532, (1.5463, 55.99)),
    (3.696, 0.078, None),
    (2.868, 0.222, (1.6672, 20.41)),
    (2.165, 0.191, None),  # 5
    (6.785, 0.289, (1.5463, 55.99)),
    (19.37, 0.149, None),
    (3.163, 0.282, (1.6403, 23.97)),
    (2.518, 0.178, None),
    (-6.903, 0.774, (1.5463, 55.99)),  # 10
    (-0.901, 0.179, None),
    (-194.995, 0.446, (1.537, 56.12)),
    (0.983, 0.555, None),
    (0.0, 0.2, (1.5168, 64.17)),
    (0.0, 0.356, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.45008, -2.6237e-02, 7.7937e-02, -3.8024e-01, 1.0433e+00, -1.6374e+00, 1.3501e+00, -4.6053e-01),
    3: (-32.327, -1.1442e-01, 6.3855e-02, 7.4038e-01, -2.6222e+00, 4.0873e+00, -3.1151e+00, 8.4518e-01),
    4: (0.76083, -3.1053e-01, 1.432e-01, 1.3276e+00, -4.5258e+00, 6.7871e+00, -4.9792e+00, 1.295e+00),
    5: (-2.2386, -1.5046e-01, 1.2266e-01, 6.2022e-01, -2.1515e+00, 2.915e+00, -1.853e+00, 3.5144e-01),
    6: (2.5171, -1.5785e-02, -2.4958e-01, 6.5173e-01, -1.3726e+00, 1.6063e+00, -1.4113e+00, 7.3272e-01),
    7: (-35.631, -7.4286e-02, -7.204e-01, 3.1482e+00, -7.5759e+00, 1.0131e+01, -7.3628e+00, 2.3648e+00),
    8: (-0.9642, -3.7624e-01, -7.9246e-02, 5.8783e-01, -8.3902e-01, 4.4469e-01, 1.4002e-01, -1.5163e-01),
    9: (-44.235, 2.4159e-02, -5.827e-01, 1.0797e+00, -1.228e+00, 8.9057e-01, -3.4685e-01, 5.3727e-02),
    10: (20.16, 4.3373e-02, -3.8327e-02, -1.6874e-01, 2.636e-01, -1.3827e-01, 3.1261e-02, -2.6136e-03),
    11: (-4.6826, -2.4553e-01, 4.0838e-01, -5.2615e-01, 4.1633e-01, -1.7335e-01, 3.5766e-02, -2.9252e-03),
    12: (6967.7, -1.6965e-01, 7.6666e-02, -5.9129e-02, 3.9172e-02, -1.2605e-02, 1.9037e-03, -1.1028e-04),
    13: (-6.46, -1.0675e-01, 5.3945e-02, -2.2505e-02, 5.9066e-03, -9.0497e-04, 7.2128e-05, -2.1873e-06),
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
