"""US10775592B2/embodiment-1: miniature camera lens, 6 elements, 4.176 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.176 / 1.9
HALF_FIELD = 40.065

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (2.511, 0.358, (1.7559, 36.43)),
    (2.776, 0.052, None),
    (3.413, 0.572, (1.6089, 70)),
    (21.435, 0.05, None),  # 5
    (5.961, 0.277, (1.597, 24.97)),
    (2.791, 0.216, None),
    (5.724, 0.339, (1.7577, 70)),
    (-135.669, 0.601, None),
    (-2.768, 0.254, (1.5309, 40)),  # 10
    (-7.365, 0.312, None),
    (1.201, 0.875, (1.578, 50.98)),
    (1.184, 0.632, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.629, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.36566, -1.3206249e-02, 4.42317e-03, -1.3738732e-02, 1.4166202e-02, -9.815927e-03, 4.024012e-03, -8.97132e-04),
    3: (3.3014, -2.3390519e-02, -4.7670469e-02, 3.654063e-02, 3.393801e-03, -1.4775662e-02, 3.182992e-03, -1.002759e-03),
    4: (4.87, 1.502365e-02, -4.2732398e-02, 1.449996e-03, 4.2922884e-02, -2.2732421e-02, -2.5338e-04, -5.50475e-04),
    5: (258.07, -1.7345877e-02, 8.637415e-03, -1.2394814e-01, 7.8436355e-02, 1.621613e-02, -1.4802148e-02, -3.20704e-04),
    6: (17.872, -1.1326764e-01, 3.590269e-03, -3.9200978e-02, -3.4361588e-02, 8.5975515e-02, -3.0900235e-02, 8.80627e-04),
    7: (-27.155, -1.0066123e-02, 3.1535269e-02, -1.4137318e-01, 1.9817948e-01, -1.2713647e-01, 3.2183359e-02, -1.186433e-03),
    8: (-89.955, -2.6758034e-02, -6.069638e-03, 6.910686e-02, -5.9903257e-02, -2.042807e-03, 2.6324053e-02, -1.0210733e-02),
    9: (-325.16, -1.204298e-02, -7.357625e-02, 1.2825254e-01, -9.6965046e-02, 4.1562868e-02, -7.498957e-03, -2.62739e-04),
    10: (-31.911, 9.7718729e-02, -3.0023557e-01, 3.9650595e-01, -4.3652248e-01, 3.0542708e-01, -1.1616865e-01, 1.7824116e-02),
    11: (12.171, -1.476756e-01, 2.1034113e-01, -2.6176835e-01, 1.7489919e-01, -6.5055121e-02, 1.27e-02, -9.57e-04),
    12: (-5.2592, -1.476756e-01, 2.8865624e-02, -3.554004e-03, 3.04724e-05, 4.48e-05, 2.55e-06, -1.02e-06),
    13: (-3.9055, -1.2132815e-01, 1.7691577e-02, -2.747528e-03, 1.78282e-04, 2.29e-06, -7.32e-07, 1.59e-08),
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
