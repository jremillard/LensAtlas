"""US10775588B2/embodiment-1: miniature camera lens, 6 elements, 4.258 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.258 / 1.9
HALF_FIELD = 39.515

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.29, None),  # 1: stop
    (2.025, 0.471, (1.7083, 54.64)),
    (3.155, 0.118, None),
    (5.584, 0.552, (1.7055, 70.02)),
    (46.958, 0.037, None),  # 5
    (6.633, 0.227, (1.6871, 29.37)),
    (2.746, 0.209, None),
    (9.707, 0.423, (1.5575, 70)),
    (-12.962, 0.443, None),
    (-4.278, 0.479, (1.5264, 40)),  # 10
    (-7.328, 0.217, None),
    (1.235, 0.728, (1.5047, 51.49)),
    (1.07, 0.585, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.581, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15489, -1.2240141e-02, 5.897746e-03, -1.2806092e-02, 1.465376e-02, -9.626709e-03, 3.988341e-03, -1.114762e-03),
    3: (3.5133, -2.1603365e-02, -4.6154235e-02, 3.9602873e-02, 6.587655e-03, -1.2838977e-02, 3.583027e-03, -1.445876e-03),
    4: (2.6219, 1.7672374e-02, -3.6610715e-02, 6.853315e-03, 4.4218044e-02, -2.3935885e-02, -8.5562e-04, 6.61157e-05),
    5: (1184.7, -1.2699665e-02, 1.1206655e-02, -1.2905081e-01, 7.4105751e-02, 1.4715735e-02, -1.4718843e-02, 3.43978e-04),
    6: (11.505, -1.179901e-01, 3.682044e-03, -3.6633064e-02, -3.1793528e-02, 8.6749784e-02, -3.1251095e-02, 1.84702e-04),
    7: (-20.341, -1.2649715e-02, 4.19978e-02, -1.2566054e-01, 1.9653578e-01, -1.300763e-01, 3.257954e-02, 8.73445e-04),
    8: (-132.09, -2.5713424e-02, -5.018614e-03, 6.9251021e-02, -6.0674833e-02, -2.103159e-03, 2.7040193e-02, -1.0911216e-02),
    9: (51.307, -1.460421e-02, -7.4589519e-02, 1.2744754e-01, -9.7367049e-02, 4.1686869e-02, -7.249838e-03, -1.06697e-04),
    10: (-65.633, 9.9322416e-02, -2.9452154e-01, 3.9507398e-01, -4.3773072e-01, 3.0519705e-01, -1.1600811e-01, 1.803786e-02),
    11: (10.726, -1.0933452e-01, 2.0727273e-01, -2.6263932e-01, 1.7463425e-01, -6.5165962e-02, 1.27e-02, -9.79e-04),
    12: (-7.6482, -1.0933452e-01, 2.9083087e-02, -3.492493e-03, 4.03926e-05, 4.63e-05, 2.74e-06, -1.01e-06),
    13: (-4.7079, -1.2989778e-01, 1.6991376e-02, -2.696058e-03, 1.81988e-04, 2.28e-06, -7.59e-07, 9.19e-09),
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
