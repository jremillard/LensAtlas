"""US11947084B2/embodiment-2: miniature camera lens, 8 elements, 8.64 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 8.64 / 2.2
HALF_FIELD = 24.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6, None),  # 1: stop
    (2.903, 0.904, (1.5444, 55.82)),
    (24.347, 0.03, None),
    (6.558, 0.21, (1.67, 19.39)),
    (5.133, 0.681, None),  # 5
    (241.484, 0.558, (1.67, 19.39)),
    (7.334, 0.61, None),
    (7.249, 0.591, (1.5346, 55.7)),
    (125.966, 1.074, None),
    (-20.034, 0.74, (1.5844, 28.22)),  # 10
    (-5.076, 0.03, None),
    (23.654, 0.24, (1.5346, 55.7)),
    (4.36, 0.746, None),
    (14.107, 0.572, (1.5346, 55.7)),
    (-242.376, 0.451, None),  # 15
    (-13.96, 0.21, (1.5346, 55.7)),
    (5.065, 0.078, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 1.064, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.39682, 1.593e-03, -4.1837e-05, 2.8585e-05, -1.2003e-05, 1.522e-06, -9.3413e-08, 3.0801e-09, -5.2673e-11, 3.6798e-13),
    3: (-82.057, -4.8915e-03, 9.3654e-03, -9.3001e-03, 5.3993e-03, -1.9508e-03, 4.4081e-04, -5.9883e-05, 4.4162e-06, -1.3467e-07),
    4: (1.792, 3.5416e-03, 1.0187e-02, -6.5708e-03, 1.7991e-03, 2.3975e-04, -2.9766e-04, 7.4488e-05, -6.3535e-06, 0.0),
    5: (0.4673, 8.4713e-03, 4.3828e-03, -1.1088e-03, 2.4307e-04, -9.9248e-04, 1.0835e-03, -5.1685e-04, 1.1773e-04, -1.0529e-05),
    6: (90.0, -2.0486e-02, 5.9769e-03, -1.6153e-03, 2.701e-04, -6.862e-05, 8.4226e-05, -5.4791e-05, 1.578e-05, -1.746e-06),
    7: (-9.4907, -1.8935e-02, 7.7897e-03, -2.1189e-03, 5.8586e-04, -6.6267e-05, -5.1065e-06, 4.0327e-06, -4.0619e-07, -2.9553e-08),
    8: (8.8297, -1.1097e-02, 2.0887e-03, -3.9707e-04, 1.68e-04, -8.6498e-05, 4.2114e-05, -9.6099e-06, 9.8934e-07, -4.0484e-08),
    9: (-90.0, -6.7799e-03, 9.5227e-04, 5.9155e-05, -2.355e-04, 1.3091e-04, -3.8004e-05, 7.3925e-06, -6.2586e-07, 0.0),
    10: (60.235, -1.7311e-02, 5.7607e-04, -1.758e-03, 1.9294e-03, -1.2078e-03, 3.9086e-04, -6.8351e-05, 5.027e-06, 0.0),
    11: (0.83947, -1.1465e-02, -1.252e-02, 1.1639e-02, -5.1183e-03, 1.1898e-03, -1.5293e-04, 1.0917e-05, -7.0507e-07, 5.8953e-08),
    12: (41.178, -5.7314e-02, -1.0581e-03, 7.6677e-03, -3.6533e-03, 6.3866e-04, 7.7443e-07, -1.341e-05, 1.4819e-06, -4.9025e-08),
    13: (-12.399, -4.3739e-02, 9.2502e-03, -1.7821e-03, -8.1571e-05, 1.1091e-04, -2.1872e-05, 2.0405e-06, -9.4404e-08, 1.7387e-09),
    14: (-76.857, -1.025e-02, -1.8033e-02, 1.0356e-02, -3.4945e-03, 6.2007e-04, -2.8268e-05, -9.5458e-06, 1.7592e-06, -9.7065e-08),
    15: (-90.0, 1.5328e-02, -3.6506e-02, 1.818e-02, -5.9823e-03, 1.3398e-03, -1.9839e-04, 1.8807e-05, -1.0525e-06, 2.6664e-08),
    16: (15.587, -3.5936e-02, -4.6172e-03, 6.4896e-03, -2.3551e-03, 4.8152e-04, -5.8832e-05, 4.2044e-06, -1.6114e-07, 2.5492e-09),
    17: (-4.6455, -6.4065e-02, 1.8221e-02, -2.9883e-03, 2.1922e-04, 6.4496e-06, -2.7919e-06, 2.463e-07, -1.0141e-08, 1.685e-10),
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
