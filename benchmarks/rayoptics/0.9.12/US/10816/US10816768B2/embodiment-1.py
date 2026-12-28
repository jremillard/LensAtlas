"""US10816768B2/embodiment-1: miniature camera lens, 6 elements, 3.658 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.658 / 2.2
HALF_FIELD = 39.255

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.806, 0.215, (1.893, 20.362)),
    (1.404, 0.035, None),
    (1.31, 0.494, (1.545, 55.987)),
    (4.961, 0.174, None),  # 5
    (2.482, 0.249, (1.661, 20.373)),
    (2.418, 0.305, None),
    (-6.899, 0.496, (1.535, 56.093)),
    (-2.231, 0.391, None),
    (-0.9, 0.264, (1.661, 20.373)),  # 10
    (-1.104, 0.035, None),
    (1.711, 0.869, (1.535, 56.093)),
    (1.183, 0.865, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.33563, -1.0829e-01, 4.2588e-02, -3.4173e-02, -2.5781e-02, 7.6812e-03, 1.0175e-01, -8.0467e-02),
    3: (-3.5091, -1.6972e-01, 1.7605e-01, -8.3933e-03, -2.4566e-01, 9.9913e-02, 4.0278e-01, -3.4411e-01),
    4: (0.55452, -3.2488e-01, 3.0727e-01, -1.8167e-01, -1.2495e-01, 1.1867e-01, 1.3596e-01, -1.7689e-01),
    5: (-69.082, -3.7595e-02, -2.5261e-03, -6.534e-02, -2.7163e-02, 9.5495e-02, 1.0669e-02, -3.4899e-02),
    6: (-2.6844, -1.8764e-01, -2.2513e-02, -8.188e-02, 7.0486e-02, 1.0313e-01, -4.8251e-02, 1.3549e-02),
    7: (-1.1074, -9.3098e-02, -6.355e-02, 5.8216e-02, 8.21e-02, -4.6447e-02, -6.825e-02, 8.7606e-02),
    8: (0.0, -8.6539e-02, -2.4826e-03, 2.5815e-02, 4.0556e-03, 3.7698e-04, -3.4382e-03, -1.9533e-02),
    9: (2.4049, -9.9672e-02, 5.1204e-02, 1.5846e-02, 3.108e-03, 5.4524e-03, 2.6838e-03, -1.9756e-03),
    10: (-4.2353, -8.3675e-02, 9.0022e-03, 2.8826e-03, -3.0624e-03, -2.9051e-03, -7.829e-04, 1.2428e-03),
    11: (-3.2482, 1.2594e-02, -2.5507e-02, 2.4317e-04, 8.7015e-04, 2.1203e-04, 7.6306e-05, -3.9022e-05),
    12: (-11.75, -1.0206e-01, 1.6069e-02, 1.4004e-04, -3.7855e-05, 1.4821e-05, -2.3143e-06, -5.9468e-07),
    13: (-5.432, -4.3891e-02, 8.4725e-03, -1.1952e-03, 5.6671e-05, -2.8304e-06, 3.2572e-07, 3.8428e-08),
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
