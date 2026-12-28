"""US10996446B2/embodiment-3: miniature camera lens, 6 elements, 3.355 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.355 / 2.2
HALF_FIELD = 41.11

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (3.051, 0.215, (1.671, 19.243)),
    (1.606, 0.047, None),
    (2.151, 0.24, (1.903, 31.005)),
    (4.424, 0.032, None),  # 5
    (2.537, 0.467, (1.545, 55.987)),
    (-29.006, 0.51, None),
    (-6.101, 0.349, (1.535, 56.093)),
    (-2.184, 0.52, None),
    (-0.781, 0.238, (1.671, 19.243)),  # 10
    (-1.108, 0.03, None),
    (2.25, 0.983, (1.883, 40.765)),
    (1.827, 0.76, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.0689, -1.5988e-01, 2.1801e-01, -2.1405e-01, 1.3532e-01, 7.3407e-02, -1.0321e-01, -9.6462e-03),
    3: (-4.9905, -1.7831e-01, 2.5511e-01, -1.2907e-01, -4.0445e-01, 2.6762e-01, 8.6479e-01, -9.2697e-01),
    4: (3.8614, -1.3597e-01, 1.354e-01, -2.446e-01, -7.4386e-02, -6.3169e-02, -2.1103e-01, 3.8084e-01),
    5: (-98.251, 1.4158e-01, 4.2008e-02, 5.1197e-02, -2.8729e-01, -3.2817e-01, 2.8395e-01, 3.3254e-01),
    6: (4.1705, -8.7324e-02, 2.5282e-01, -3.0858e-01, -7.5703e-02, 1.0763e-01, 1.2108e-01, -2.2856e-01),
    7: (72.614, -8.8522e-02, -4.9827e-02, -4.7301e-02, 3.2981e-02, 7.4172e-03, 6.1916e-02, -1.6232e-01),
    8: (-43.727, -1.0912e-01, -3.7001e-02, -2.6163e-02, -1.9434e-02, 8.488e-02, 5.0192e-02, -4.6125e-02),
    9: (2.325, -4.0974e-02, 1.5059e-02, -1.851e-02, -6.0905e-03, 2.8316e-02, 3.4586e-02, -7.1309e-03),
    10: (-3.9047, -8.4931e-02, -4.9835e-04, -1.8796e-02, 7.3509e-03, 8.3201e-03, -1.5907e-03, -4.5109e-03),
    11: (-2.914, -1.6972e-02, -1.1587e-02, 7.775e-03, 3.0197e-03, 1.1324e-03, 4.9447e-04, -4.8189e-04),
    12: (-25.447, -1.0365e-01, 1.7028e-02, 6.8614e-04, 6.0782e-05, -3.0648e-05, -2.3623e-05, 3.5317e-06),
    13: (-8.5741, -5.2145e-02, 1.1808e-02, -2.0732e-03, 1.6748e-04, 8.9933e-07, -1.0362e-06, 3.1635e-08),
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
