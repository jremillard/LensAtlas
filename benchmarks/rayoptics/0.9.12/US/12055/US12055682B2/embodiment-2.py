"""US12055682B2/embodiment-2: miniature camera lens, 8 elements, 8.159 mm, f/2. RayOptics 0.9.12.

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
EPD = 8.159 / 2
HALF_FIELD = 23.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.504, None),  # 1: stop
    (3.032, 0.891, (1.55, 64.1)),
    (13.259, 0.185, None),
    (-40.711, 0.208, (1.6217, 24.58)),
    (39.883, 0.032, None),  # 5
    (3.87, 0.732, (1.55, 64.1)),
    (7.52, 0.357, None),
    (29.769, 0.404, (1.66, 21.5)),
    (6.266, 0.568, None),
    (-26.569, 0.638, (1.6435, 21.84)),  # 10
    (-15.606, 0.823, None),
    (-9.652, 0.74, (1.6157, 25.09)),
    (-5.886, 0.207, None),
    (-8.132, 0.355, (1.5509, 43.7)),
    (8.757, 0.182, None),  # 15
    (3.901, 0.811, (1.5346, 55.69)),
    (3.528, 0.35, None),
    (0.0, 0.21, (1.52, 64.1)),
    (0.0, 0.886, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.39141, -2.2727e-04, 3.6844e-04, -3.8142e-04, 3.8108e-04, -2.5845e-04, 1.0388e-04, -2.4049e-05, 2.9485e-06, -1.4749e-07),
    3: (-36.313, -9.8889e-03, 8.1496e-03, -2.0042e-03, -1.2924e-03, 1.3658e-03, -5.4632e-04, 1.1578e-04, -1.2791e-05, 5.7914e-07),
    4: (27.135, 1.2613e-02, 6.88e-03, -5.3253e-03, 1.0281e-03, 5.5933e-04, -3.7356e-04, 9.4046e-05, -1.1363e-05, 5.3075e-07),
    5: (288.55, 1.4746e-02, -9.9122e-04, 4.7522e-03, -6.3934e-03, 3.9512e-03, -1.3696e-03, 2.8903e-04, -3.5515e-05, 1.9344e-06),
    6: (-5.5807, -3.3744e-03, -1.4168e-03, 1.112e-02, -1.0471e-02, 5.1324e-03, -1.4872e-03, 2.7682e-04, -3.3731e-05, 2.1216e-06),
    7: (-109.83, 1.5937e-02, -2.2137e-02, 2.603e-02, -2.0685e-02, 1.0123e-02, -2.9089e-03, 4.5862e-04, -3.32e-05, 5.5969e-07),
    8: (-816.96, -1.2398e-03, 6.6466e-03, -3.1387e-03, -2.3064e-03, 3.3114e-03, -1.5605e-03, 4.064e-04, -6.945e-05, 6.232e-06),
    9: (-1.4543, 1.1794e-03, 4.7026e-03, 2.0523e-03, -1.2763e-02, 1.7251e-02, -1.2039e-02, 5.0791e-03, -1.1997e-03, 1.1849e-04),
    10: (300.0, -2.0718e-02, 4.372e-03, -7.8989e-03, 1.2377e-02, -1.3266e-02, 9.985e-03, -4.4402e-03, 1.0687e-03, -1.0905e-04),
    11: (79.085, -2.094e-02, 4.4662e-03, -7.4079e-03, 8.6819e-03, -7.0744e-03, 3.9895e-03, -1.3544e-03, 2.4141e-04, -1.7243e-05),
    12: (30.966, -2.8596e-02, 3.6007e-03, 2.2515e-03, -1.2815e-02, 1.3442e-02, -8.3399e-03, 3.236e-03, -7.117e-04, 6.7049e-05),
    13: (5.4744, -2.6483e-02, 3.7252e-03, 1.6383e-02, -2.3052e-02, 1.4656e-02, -5.4305e-03, 1.2301e-03, -1.5974e-04, 9.1799e-06),
    14: (2.0994, 1.7236e-02, -4.0961e-02, 3.6402e-02, -2.5124e-02, 1.1993e-02, -3.6596e-03, 6.8541e-04, -7.2652e-05, 3.3698e-06),
    15: (-350.0, 4.1262e-02, -3.4493e-02, 1.1863e-02, -1.9526e-03, 5.0411e-05, 3.7833e-05, -6.761e-06, 4.853e-07, -1.3171e-08),
    16: (-44.321, -2.8007e-02, 1.4773e-02, -8.9652e-03, 3.9049e-03, -1.0658e-03, 1.7993e-04, -1.8272e-05, 1.0241e-06, -2.4371e-08),
    17: (-18.868, -3.5553e-02, 1.1982e-02, -4.7646e-03, 1.539e-03, -3.5844e-04, 5.6372e-05, -5.6776e-06, 3.2983e-07, -8.3216e-09),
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
