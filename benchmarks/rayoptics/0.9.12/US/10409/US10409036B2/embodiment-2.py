"""US10409036B2/embodiment-2: miniature camera lens, 6 elements, 4.351 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.351 / 2.2
HALF_FIELD = 41.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.697, 0.512, (1.5439, 55.95)),
    (5.642, 0.055, None),
    (5.4, 0.245, (1.902, 25.1)),
    (2.956, 0.456, None),  # 5
    (23.173, 0.683, (1.5439, 55.95)),
    (-3.956, 0.243, None),
    (-4.211, 0.268, (1.6355, 23.97)),
    (-8.792, 0.363, None),
    (2.47, 0.599, (1.5352, 56.12)),  # 10
    (34.038, 0.876, None),
    (-1.446, 0.2, (1.713, 53.87)),
    (-11.86, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.139, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10814, 1.5837e-02, -3.8655e-03, 1.2482e-03, 1.6459e-02, -7.2173e-03, 1.8437e-03, -4.9373e-04),
    3: (18.756, -1.4493e-01, 1.3276e-01, -1.6278e-02, -2.8661e-02, 7.6067e-03, 2.4648e-03, -6.5808e-03),
    4: (20.679, -1.5143e-01, 1.6293e-01, -5.8459e-02, -2.1452e-02, 1.0214e-02, 9.7693e-03, -1.3574e-02),
    5: (5.3015, -5.6221e-02, 7.8475e-02, -2.993e-02, 1.3401e-02, -3.5707e-02, 4.2169e-02, -1.6849e-02),
    6: (0.0, -5.2708e-02, 5.9311e-04, -2.1767e-02, -1.0924e-02, 2.3602e-02, -3.3057e-02, 1.7066e-02),
    7: (0.50427, -6.2364e-02, -1.5072e-02, -2.0419e-03, 9.3568e-04, -1.1608e-02, 1.0472e-02, -3.4377e-03),
    8: (-42.101, -1.2789e-01, 7.4167e-02, -1.3209e-02, -1.4131e-04, 2.3729e-03, -1.2892e-03, 1.7585e-04),
    9: (-0.020777, -1.22e-01, 6.0181e-02, -7.8797e-04, -2.0065e-03, -2.8923e-04, 1.1663e-04, -7.6982e-06),
    10: (-3.9264, -5.4381e-02, 9.6684e-04, -7.6692e-04, -1.1029e-03, 6.386e-04, -1.8469e-04, 2.1459e-05),
    11: (-178.77, 3.3642e-02, -3.1845e-02, 9.0493e-03, -1.5397e-03, 1.7979e-04, -1.5742e-05, 7.675e-07),
    12: (-1.543, 2.1238e-02, -1.5624e-02, 5.8456e-03, -9.8469e-04, 9.0533e-05, -4.2273e-06, 5.6157e-08),
    13: (-11.742, 6.5493e-03, -7.9749e-03, 2.6726e-03, -5.0928e-04, 5.2828e-05, -2.6628e-06, 5.3359e-08),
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
