"""US12032132B2/embodiment-3: miniature camera lens, 8 elements, 7.247 mm, f/1.69. RayOptics
0.9.12.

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
EPD = 7.247 / 1.69
HALF_FIELD = 24.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.859, None),  # 1: stop
    (2.651, 1.337, (1.5444, 55.82)),
    (14.458, 0.071, None),
    (15.36, 0.334, (1.5661, 37.71)),
    (168.58, 0.034, None),  # 5
    (9.346, 0.23, (1.67, 19.39)),
    (3.884, 0.376, None),
    (16.979, 0.379, (1.5444, 55.82)),
    (39.035, 0.077, None),
    (12.403, 0.228, (1.661, 20.53)),  # 10
    (15.807, 0.868, None),
    (-5.256, 0.23, (1.67, 19.39)),
    (-8.492, 0.142, None),
    (9.902, 0.475, (1.6153, 25.94)),
    (-65.395, 1.442, None),  # 15
    (-13.611, 0.511, (1.5444, 55.82)),
    (4.077, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.323, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.12866, 2.4924e-04, -2.9632e-03, 3.6955e-03, -2.7576e-03, 1.1355e-03, -2.6741e-04, 3.1861e-05, -1.4379e-06, -6.1394e-09),
    3: (-0.48115, -6.8666e-03, -4.1724e-04, -1.5281e-03, 1.242e-03, -4.397e-04, 8.7406e-05, -9.6854e-06, 4.8898e-07, -3.4088e-09),
    4: (42.816, -1.2297e-02, 3.7372e-03, -3.763e-03, 3.6427e-03, -1.7253e-03, 4.9117e-04, -8.4951e-05, 8.4584e-06, -4.0829e-07),
    5: (199.0, 3.8834e-04, 5.8547e-03, -1.0069e-02, 1.1198e-02, -7.0748e-03, 2.7579e-03, -6.6814e-04, 9.2219e-05, -5.5241e-06),
    6: (6.4363, -4.7094e-03, 3.3632e-04, -3.7447e-03, 4.8076e-03, -3.3078e-03, 1.453e-03, -3.991e-04, 6.3496e-05, -4.4571e-06),
    7: (2.9976, -1.6141e-02, 2.4318e-03, -3.4759e-03, 1.2209e-03, 7.196e-04, -9.0025e-04, 3.9492e-04, -8.0641e-05, 6.9007e-06),
    8: (92.607, -6.9378e-03, -1.0776e-02, 2.3975e-02, -3.2443e-02, 2.4991e-02, -1.1724e-02, 3.3304e-03, -5.253e-04, 3.5501e-05),
    9: (0.55969, -6.8931e-02, 8.7541e-02, -7.2322e-02, 3.2993e-02, -8.0348e-03, 5.6001e-04, 2.1551e-04, -5.7308e-05, 4.3108e-06),
    10: (-112.7, -8.9845e-02, 1.069e-01, -8.674e-02, 3.7983e-02, -7.9403e-03, -3.277e-04, 5.9721e-04, -1.3018e-04, 9.5474e-06),
    11: (-94.203, -4.2319e-02, 3.3819e-02, -2.4645e-02, 8.2611e-03, -8.8612e-04, -2.9672e-04, 1.2034e-04, -1.7441e-05, 9.0363e-07),
    12: (4.0804, 9.6984e-03, -9.1357e-03, -3.0308e-03, 1.253e-03, -5.6656e-04, 6.6558e-05, -9.0965e-06, 4.4114e-06, -5.1559e-07),
    13: (4.5902, -9.9589e-03, -6.7496e-03, 1.838e-03, -1.5234e-03, 4.6901e-04, -8.6981e-05, 7.01e-06, -1.4315e-06, 1.29e-07),
    14: (-44.269, -4.8988e-02, -3.9121e-03, -4.5369e-04, 5.588e-04, -6.9834e-05, -1.1599e-05, -7.1421e-06, -1.2741e-06, 1.7473e-07),
    15: (-181.86, -2.7022e-02, -7.0269e-03, 1.6065e-03, -6.7466e-05, 1.3261e-05, -5.7513e-06, -1.6341e-06, -1.1996e-07, 1.3584e-07),
    16: (13.94, -5.9823e-02, 1.2993e-02, -2.2325e-03, 2.912e-04, -2.4624e-05, 1.2753e-06, -7.9207e-08, -3.1822e-09, 1.3296e-09),
    17: (-21.513, -3.8774e-02, 9.2128e-03, -1.8209e-03, 2.2227e-04, -1.6689e-05, 7.3978e-07, -2.5313e-08, 6.6063e-10, -9.4908e-13),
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
