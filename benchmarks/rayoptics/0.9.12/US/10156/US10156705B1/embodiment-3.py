"""US10156705B1/embodiment-3: miniature camera lens, 6 elements, 4.461 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.461 / 2.2
HALF_FIELD = 41.165

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.725, 0.594, (1.5439, 55.95)),
    (10.977, 0.051, None),
    (5.904, 0.292, (1.6448, 22.44)),
    (2.765, 0.481, None),  # 5
    (-1334.586, 0.467, (1.5439, 55.95)),
    (-6.47, 0.219, None),
    (-3.644, 0.402, (1.6355, 23.97)),
    (-9.438, 0.323, None),
    (3.218, 0.463, (1.741, 52.64)),  # 10
    (50.522, 0.959, None),
    (-1.392, 0.25, (1.5352, 56.12)),
    (-7.26, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.32717, 4.6227e-03, 2.3189e-03, -2.1252e-02, 2.8783e-03, -1.3957e-03, 9.6873e-03, -1.2479e-02),
    3: (49.372, -1.2286e-01, 1.1409e-01, -3.7273e-02, -4.2459e-02, 4.4878e-03, 8.5079e-03, -2.5541e-03),
    4: (23.17, -1.3858e-01, 1.8512e-01, -6.601e-02, -3.3184e-02, 3.387e-03, 1.1098e-02, -8.4398e-04),
    5: (4.7382, -4.4395e-02, 8.9586e-02, -4.5643e-02, 8.8829e-03, -2.1604e-02, 5.566e-02, -3.5108e-02),
    6: (0.0, -7.221e-02, -1.5562e-02, -1.2928e-02, -2.202e-02, 3.0119e-02, -1.7598e-02, 1.243e-02),
    7: (-40.62, -7.221e-02, -2.8962e-02, 5.4641e-03, 6.2296e-03, -1.2958e-02, 7.9728e-03, -6.6271e-04),
    8: (-34.283, -1.1381e-01, 7.6962e-02, -1.4954e-02, -5.5566e-04, 2.1335e-03, -1.3197e-03, 1.924e-04),
    9: (-15.863, -1.1728e-01, 5.8438e-02, -1.1391e-03, -2.0909e-03, -3.1307e-04, 1.1294e-04, -9.3213e-07),
    10: (-1.3585, -5.9128e-02, 6.4146e-04, -2.5818e-04, -8.8585e-04, 6.0361e-04, -1.922e-04, 2.2448e-05),
    11: (0.0, 2.4027e-02, -3.015e-02, 8.9774e-03, -1.6174e-03, 1.7676e-04, -1.443e-05, 7.8741e-07),
    12: (-1.5745, 2.365e-02, -1.5553e-02, 5.821e-03, -9.9126e-04, 8.9471e-05, -4.238e-06, 8.5557e-08),
    13: (-311.68, 3.5101e-03, -8.2841e-03, 2.6947e-03, -5.1309e-04, 5.2813e-05, -2.6896e-06, 6.0229e-08),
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
