"""US11754811B2/embodiment-1: miniature camera lens, 8 elements, 9.178 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 9.178 / 2.2
HALF_FIELD = 22.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6, None),  # 1: stop
    (3.3, 0.946, (1.5444, 55.82)),
    (-223.243, 0.24, None),
    (-21.229, 0.216, (1.67, 19.39)),
    (-12.392, 0.03, None),  # 5
    (10.083, 0.448, (1.67, 19.39)),
    (3.418, 1.327, None),
    (7.753, 0.284, (1.67, 19.39)),
    (8.985, 0.798, None),
    (8.896, 0.646, (1.5346, 55.7)),  # 10
    (28.762, 1.118, None),
    (-92.46, 0.625, (1.5844, 28.22)),
    (-18.373, 0.318, None),
    (4.079, 0.448, (1.5346, 55.7)),
    (2.29, 0.638, None),  # 15
    (-6.821, 0.4, (1.5346, 55.7)),
    (-12.17, 0.62, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.296, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.19203, 5.7496e-04, 4.6516e-06, -1.7326e-06, 2.3835e-06, -6.1208e-07, 5.802e-08, -2.6073e-09, 5.6562e-11, -4.7842e-13),
    3: (-146.25, 8.3184e-04, 2.8376e-04, -1.1349e-04, 2.0275e-05, -2.2439e-06, 1.5505e-07, -6.4232e-09, 1.4493e-10, -1.3623e-12),
    4: (82.395, -7.6861e-03, 4.57e-03, -1.6842e-03, 2.5442e-04, 1.8251e-05, -9.8731e-06, 8.6341e-07, 0.0, 0.0),
    5: (-77.611, -6.8217e-04, -1.1254e-03, 3.0953e-04, -2.9897e-04, 1.6045e-04, -3.9823e-05, 4.7112e-06, -2.176e-07, 0.0),
    6: (-6.7887, 7.1919e-03, -2.7917e-03, 5.8612e-04, 5.3984e-06, -9.5697e-06, -1.1727e-06, 2.6829e-07, 0.0, 0.0),
    7: (-2.0279, -8.0538e-04, 5.1038e-03, -2.1081e-03, 9.7854e-04, -3.1792e-04, 7.3785e-05, -9.4277e-06, 4.8893e-08, 8.7508e-08),
    8: (3.5509, -1.6205e-02, 1.7489e-03, 4.4392e-05, -1.1153e-04, 5.8002e-05, -5.7139e-06, -2.618e-07, 0.0, 0.0),
    9: (-18.561, -1.6062e-02, 1.9673e-03, 2.2649e-04, -3.7925e-04, 2.4277e-04, -8.1423e-05, 1.7882e-05, -2.265e-06, 1.1319e-07),
    10: (-0.47335, -1.3563e-02, 3.9892e-04, 4.5584e-04, -1.9658e-04, 4.0061e-05, -2.9973e-06, -5.7588e-09, 0.0, 0.0),
    11: (-90.0, -1.4694e-02, -9.2971e-04, 1.0246e-03, -4.3148e-04, 1.0284e-04, -1.5896e-05, 1.5679e-06, -7.8046e-08, 0.0),
    12: (-98.99, -1.0521e-03, -1.2306e-02, 5.3593e-03, -1.9838e-03, 5.2802e-04, -9.5485e-05, 9.7482e-06, -3.9681e-07, 0.0),
    13: (33.839, -1.698e-03, -9.6131e-03, 3.7437e-03, -9.2822e-04, 1.7014e-04, -2.7237e-05, 3.5845e-06, -3.0296e-07, 1.1601e-08),
    14: (-18.285, -6.8387e-02, 8.5046e-03, -3.9316e-03, 2.7672e-03, -9.8699e-04, 1.9503e-04, -2.2004e-05, 1.3106e-06, -3.1526e-08),
    15: (-8.1132, -3.3601e-02, 7.5476e-04, 2.536e-03, -1.1039e-03, 2.2616e-04, -2.611e-05, 1.748e-06, -6.3502e-08, 9.6944e-10),
    16: (2.4243, -2.162e-02, 2.241e-02, -8.1084e-03, 1.6152e-03, -2.1652e-04, 2.0645e-05, -1.3143e-06, 4.8462e-08, -7.6538e-10),
    17: (9.0268, -2.473e-02, 1.4544e-02, -4.0087e-03, 6.6164e-04, -7.1994e-05, 5.2266e-06, -2.4253e-07, 6.4654e-09, -7.5007e-11),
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
