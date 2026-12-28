"""US10409036B2/embodiment-3: miniature camera lens, 6 elements, 4.219 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.219 / 2.2
HALF_FIELD = 42.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.704, 0.6, (1.5439, 55.95)),
    (4.031, 0.12, None),
    (4.725, 0.161, (2.1019, 16.79)),
    (3.456, 0.374, None),  # 5
    (-52.998, 0.715, (1.5439, 55.95)),
    (-3.751, 0.175, None),
    (-3.738, 0.257, (1.6355, 23.97)),
    (-7.529, 0.335, None),
    (2.264, 0.597, (1.5352, 56.12)),  # 10
    (108.338, 0.965, None),
    (-1.453, 0.194, (1.713, 53.87)),
    (-11.968, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.135, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.042942, 1.813e-02, -1.6708e-02, 1.8636e-02, 3.7672e-02, -2.1721e-02, -2.5502e-02, 2.2839e-02),
    3: (14.521, -8.1945e-02, 6.2701e-02, -7.3991e-04, 4.6633e-03, 2.9735e-03, -1.9709e-02, 1.5387e-03),
    4: (18.667, -1.1435e-01, 1.2966e-01, -4.9298e-02, -3.0479e-03, -4.1928e-04, -8.4329e-03, -1.0818e-02),
    5: (5.8581, -6.6401e-02, 1.1722e-01, -2.9264e-02, -9.2094e-04, -4.0733e-02, 4.147e-02, -1.5874e-02),
    6: (0.0, -6.468e-02, 1.324e-02, -2.3861e-02, -2.0912e-02, 2.2556e-02, -2.4935e-02, 1.7816e-02),
    7: (1.0711, -6.617e-02, -8.8442e-03, -3.9047e-03, 1.0895e-03, -1.2349e-02, 1.0665e-02, -3.2973e-03),
    8: (-30.693, -1.2141e-01, 7.353e-02, -1.3347e-02, -3.2922e-04, 2.3984e-03, -1.2581e-03, 1.8574e-04),
    9: (1.0325, -1.255e-01, 6.0262e-02, -7.6716e-04, -1.94e-03, -2.8593e-04, 1.0439e-04, -3.7847e-06),
    10: (-4.4381, -4.7699e-02, 5.4382e-03, -2.751e-03, -8.2031e-04, 6.8757e-04, -1.8221e-04, 1.4671e-05),
    11: (980.41, 4.1269e-02, -3.2175e-02, 8.9371e-03, -1.5543e-03, 1.7945e-04, -1.564e-05, 8.4203e-07),
    12: (-1.4612, 1.957e-02, -1.5757e-02, 5.8461e-03, -9.8363e-04, 9.0744e-05, -4.156e-06, 4.8157e-08),
    13: (5.5276, 6.8322e-03, -8.0286e-03, 2.6821e-03, -5.0925e-04, 5.2774e-05, -2.6832e-06, 5.3831e-08),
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
