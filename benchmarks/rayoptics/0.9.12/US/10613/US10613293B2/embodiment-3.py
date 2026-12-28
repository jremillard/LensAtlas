"""US10613293B2/embodiment-3: miniature camera lens, 6 elements, 4.048 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.048 / 2.2
HALF_FIELD = 44.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (2.061, 0.442, (1.5449, 55.93)),
    (17.325, 0.06, None),
    (4.375, 0.24, (1.6713, 19.24)),
    (2.99, 0.35, None),  # 5
    (-7.009, 0.22, (1.8929, 20.36)),
    (-17.617, 0.098, None),
    (13.594, 0.621, (1.5352, 56.09)),
    (-37.537, 0.546, None),
    (6.205, 0.749, (1.5352, 56.09)),  # 10
    (-1.911, 0.821, None),
    (-1.695, 0.215, (1.7292, 54.68)),
    (7.353, 0.117, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.037937, -4.1203e-03, 5.5916e-03, -2.812e-02, 1.0047e-02, 5.667e-03, -1.032e-02, 2.6084e-04),
    3: (-99.455, 2.386e-03, -2.9836e-02, 3.0536e-03, 3.2636e-03, 1.0266e-03, -5.9498e-03, -2.9198e-04),
    4: (2.0003, -7.5264e-03, -1.8991e-02, 1.2113e-02, 9.241e-03, -3.0385e-04, -9.8917e-04, -9.7066e-04),
    5: (0.20574, -1.9976e-02, -8.8681e-03, -8.9545e-03, -9.4447e-04, 2.0891e-03, 1.1818e-03, -4.1956e-03),
    6: (14.729, -1.5355e-02, -2.1853e-02, -5.1752e-03, -2.1101e-03, -2.9217e-03, -2.7111e-04, 2.4499e-03),
    7: (100.46, -1.3891e-02, 1.3391e-02, 6.9946e-03, 7.7284e-04, 3.2189e-04, -8.407e-05, 1.5599e-04),
    8: (-156.9, -8.6213e-02, 3.7657e-02, -1.7595e-03, 5.3891e-05, 5.467e-04, -1.6263e-04, -2.1604e-04),
    9: (0.0, -8.786e-02, 1.0291e-03, -2.4255e-03, 1.6227e-03, -8.3772e-04, -9.9209e-05, 1.8057e-04),
    10: (-3.5268, -2.7592e-02, 4.7536e-03, -2.8054e-03, 1.9899e-04, -1.8772e-05, 2.9145e-06, 8.0328e-07),
    11: (-0.45782, 4.4288e-02, 2.5754e-03, -1.6713e-03, 2.0699e-04, 2.8607e-05, -6.9768e-06, 3.5568e-07),
    12: (-3.5598, -3.4898e-02, 6.6522e-03, 1.2504e-04, -6.1729e-05, -4.4311e-06, 8.159e-07, -1.9071e-08),
    13: (4.2621, -3.3938e-02, 3.9698e-03, -2.5996e-04, -2.2858e-07, -4.0715e-06, 8.365e-07, -4.3727e-08),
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
