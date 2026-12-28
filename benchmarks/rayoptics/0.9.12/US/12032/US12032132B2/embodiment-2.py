"""US12032132B2/embodiment-2: miniature camera lens, 8 elements, 7.247 mm, f/1.69. RayOptics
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
HALF_FIELD = 24.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.86, None),  # 1: stop
    (2.652, 1.36, (1.5444, 55.82)),
    (15.867, 0.075, None),
    (16.41, 0.323, (1.5661, 37.71)),
    (78.849, 0.045, None),  # 5
    (8.935, 0.23, (1.67, 19.39)),
    (3.882, 0.388, None),
    (17.472, 0.357, (1.5444, 55.82)),
    (19.97, 0.08, None),
    (9.666, 0.245, (1.661, 20.53)),  # 10
    (13.769, 0.889, None),
    (-5.839, 0.233, (1.67, 19.39)),
    (-9.489, 0.097, None),
    (9.314, 0.451, (1.6153, 25.94)),
    (-111.186, 1.442, None),  # 15
    (-15.761, 0.536, (1.5444, 55.82)),
    (3.814, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.12736, 3.003e-04, -2.9543e-03, 3.6943e-03, -2.7574e-03, 1.1356e-03, -2.674e-04, 3.186e-05, -1.4391e-06, -6.4945e-09),
    3: (-1.8141, -6.969e-03, -3.8754e-04, -1.5219e-03, 1.2421e-03, -4.3988e-04, 8.7355e-05, -9.6929e-06, 4.8829e-07, -3.4337e-09),
    4: (44.819, -1.1961e-02, 3.7548e-03, -3.7596e-03, 3.6453e-03, -1.7244e-03, 4.9132e-04, -8.4948e-05, 8.4504e-06, -4.1187e-07),
    5: (6.6453, 1.4281e-04, 5.7875e-03, -1.0073e-02, 1.1197e-02, -7.0752e-03, 2.7579e-03, -6.6813e-04, 9.2218e-05, -5.5265e-06),
    6: (6.3844, -4.7277e-03, 3.2053e-04, -3.7569e-03, 4.8067e-03, -3.3076e-03, 1.4531e-03, -3.9909e-04, 6.3502e-05, -4.453e-06),
    7: (3.1154, -1.5439e-02, 2.5362e-03, -3.4437e-03, 1.2248e-03, 7.2055e-04, -8.9985e-04, 3.9507e-04, -8.0555e-05, 6.9626e-06),
    8: (96.643, -6.5718e-03, -1.078e-02, 2.3991e-02, -3.2434e-02, 2.4993e-02, -1.1724e-02, 3.3302e-03, -5.2537e-04, 3.5498e-05),
    9: (-89.37, -6.9374e-02, 8.7509e-02, -7.2362e-02, 3.2979e-02, -8.0377e-03, 5.5971e-04, 2.1563e-04, -5.7217e-05, 4.3512e-06),
    10: (-81.3, -9.0152e-02, 1.0675e-01, -8.6755e-02, 3.7982e-02, -7.9405e-03, -3.2788e-04, 5.971e-04, -1.3018e-04, 9.5902e-06),
    11: (-111.82, -4.2405e-02, 3.3917e-02, -2.4624e-02, 8.2616e-03, -8.8726e-04, -2.9713e-04, 1.2027e-04, -1.7478e-05, 8.6207e-07),
    12: (4.7837, 8.8231e-03, -9.5188e-03, -3.0804e-03, 1.2354e-03, -5.706e-04, 6.4458e-05, -1.0499e-05, 3.6861e-06, -7.9774e-07),
    13: (6.0025, -1.038e-02, -6.648e-03, 1.8223e-03, -1.5287e-03, 4.701e-04, -8.5865e-05, 7.1786e-06, -1.5389e-06, 4.7232e-08),
    14: (-35.453, -4.8212e-02, -3.404e-03, -2.9978e-04, 5.9414e-04, -6.2544e-05, -1.0956e-05, -6.9535e-06, -1.1109e-06, 2.6869e-07),
    15: (-184.65, -2.6219e-02, -7.0794e-03, 1.6006e-03, -6.0157e-05, 1.5483e-05, -5.6375e-06, -1.6381e-06, -1.2566e-07, 1.2516e-07),
    16: (23.534, -5.8943e-02, 1.2993e-02, -2.2412e-03, 2.9439e-04, -2.4253e-05, 1.264e-06, -7.9775e-08, -3.0977e-09, 1.1138e-09),
    17: (-17.128, -3.8399e-02, 9.2137e-03, -1.8085e-03, 2.2245e-04, -1.6736e-05, 7.3946e-07, -2.4809e-08, 6.9799e-10, -5.4604e-12),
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
