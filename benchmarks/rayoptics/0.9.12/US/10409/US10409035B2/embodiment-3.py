"""US10409035B2/embodiment-3: miniature camera lens, 6 elements, 4.362 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.362 / 2.2
HALF_FIELD = 41.645

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.959, 0.442, (1.7335, 51.78)),
    (6.753, 0.046, None),
    (6.928, 0.27, (1.6448, 22.44)),
    (3.152, 0.395, None),  # 5
    (-22.108, 0.718, (1.5439, 55.95)),
    (-4.757, 0.275, None),
    (-4.043, 0.335, (1.6355, 23.97)),
    (-12.644, 0.355, None),
    (3.188, 0.578, (1.5352, 56.12)),  # 10
    (-10.876, 0.815, None),
    (-1.453, 0.257, (1.5352, 56.12)),
    (-9.616, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.46266, 2.6655e-03, -5.7792e-03, -1.9195e-02, 2.5063e-04, -9.9037e-03, 4.4483e-03, -8.2869e-03),
    3: (14.927, -1.2812e-01, 9.0096e-02, -3.5671e-02, -3.4628e-02, 7.2237e-03, 4.4276e-03, -3.5874e-03),
    4: (31.28, -1.5479e-01, 1.908e-01, -5.5115e-02, -2.6141e-02, 6.5369e-03, 1.0444e-02, -4.7062e-03),
    5: (5.4778, -3.2773e-02, 6.9944e-02, -2.8243e-02, 2.0256e-02, -3.177e-02, 4.3212e-02, -2.0859e-02),
    6: (0.0, -6.4269e-02, -1.3865e-02, -1.5321e-02, -1.243e-02, 3.4211e-02, -1.8669e-02, 1.8609e-02),
    7: (-27.775, -7.2814e-02, -1.8553e-02, 9.974e-03, 6.3885e-03, -1.2963e-02, 9.3866e-03, -1.1448e-03),
    8: (-38.411, -1.2818e-01, 7.194e-02, -1.3554e-02, -2.2147e-04, 2.5007e-03, -1.2908e-03, 1.0504e-04),
    9: (-48.36, -1.2018e-01, 5.974e-02, -1.2841e-03, -2.1436e-03, -3.2364e-04, 1.142e-04, -1.0209e-06),
    10: (-3.4097, -6.4802e-02, 3.3466e-03, -1.7959e-05, -9.6045e-04, 5.9244e-04, -1.9232e-04, 1.992e-05),
    11: (0.0, 3.0921e-02, -3.0079e-02, 9.0945e-03, -1.5824e-03, 1.6823e-04, -1.6782e-05, 1.0989e-06),
    12: (-1.7104, 2.2057e-02, -1.5703e-02, 5.8173e-03, -9.903e-04, 8.9642e-05, -4.2316e-06, 8.3901e-08),
    13: (-17.744, 4.6085e-03, -8.3262e-03, 2.6502e-03, -5.1179e-04, 5.2723e-05, -2.6553e-06, 5.9636e-08),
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
