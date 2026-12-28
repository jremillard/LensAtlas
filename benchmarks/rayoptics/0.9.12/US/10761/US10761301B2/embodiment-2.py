"""US10761301B2/embodiment-2: miniature camera lens, 6 elements, 3.419 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.419 / 2
HALF_FIELD = 40.475

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.07, None),  # 1: stop
    (2.238, 0.215, (1.671, 19.243)),
    (1.592, 0.035, None),
    (1.758, 0.531, (1.772, 49.598)),
    (12.448, 0.237, None),  # 5
    (6.811, 0.261, (1.661, 20.373)),
    (7.514, 0.334, None),
    (-5.101, 0.476, (1.788, 47.369)),
    (-2.302, 0.195, None),
    (-1.077, 0.48, (1.671, 19.243)),  # 10
    (-1.43, 0.035, None),
    (2.398, 0.806, (1.535, 56.093)),
    (1.355, 0.785, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.8328, -1.5269e-01, 5.6509e-02, -3.95e-02, -3.0187e-02, 3.1769e-02, 6.0138e-02, -5.3472e-02),
    3: (-7.0734, -1.3986e-01, 1.8013e-01, -8.6678e-02, -2.2423e-01, 1.3676e-01, 2.3474e-01, -1.9063e-01),
    4: (1.0208, -1.4987e-01, 2.462e-01, -1.2612e-01, -1.8087e-01, 6.6553e-02, 2.4243e-01, -1.9839e-01),
    5: (67.526, -4.6429e-02, 4.6965e-02, 7.1103e-03, -5.9558e-02, -2.6391e-03, -8.0825e-02, 5.9801e-02),
    6: (43.211, -1.355e-01, 4.1595e-03, 1.9271e-02, 9.1707e-02, -2.6813e-01, 2.3269e-02, 1.1656e-01),
    7: (21.041, -9.047e-02, 1.9971e-02, 5.2166e-02, 3.5501e-02, -4.6893e-02, -7.8688e-02, 1.0997e-01),
    8: (0.0, -1.4888e-01, -6.7034e-03, 4.1116e-03, 9.5567e-03, 3.9706e-02, -1.5128e-02, -7.5531e-03),
    9: (2.0354, -1.276e-01, 4.2395e-02, 1.5982e-02, -3.9257e-03, -2.8515e-03, 3.9353e-03, -3.1608e-04),
    10: (-4.2643, -8.1161e-02, 4.9746e-02, -1.9708e-02, -8.1016e-03, -8.5846e-04, -3.9816e-05, 1.6467e-04),
    11: (-4.0446, 6.7164e-02, -3.7492e-02, 3.0278e-03, 1.3535e-03, 1.9213e-04, 6.466e-05, -6.3582e-05),
    12: (-10.143, -1.1936e-01, 2.0149e-02, -7.2506e-07, 4.0186e-05, -1.2849e-06, -5.3231e-06, -1.5342e-06),
    13: (-6.4211, -5.1538e-02, 1.1714e-02, -2.447e-03, 2.7079e-04, -8.4532e-06, -1.9909e-06, 2.0197e-07),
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
