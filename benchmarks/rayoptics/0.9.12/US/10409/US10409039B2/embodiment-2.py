"""US10409039B2/embodiment-2: miniature camera lens, 6 elements, 3.805 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.805 / 2.1
HALF_FIELD = 38.185

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.072, 0.24, (1.8211, 24.06)),
    (1.541, 0.047, None),
    (1.442, 0.638, (1.5445, 55.99)),
    (-15.864, 0.623, None),  # 5
    (-4.263, 0.493, (1.9229, 20.88)),
    (-66.899, 0.129, None),
    (-2.508, 0.489, (1.5352, 56.09)),
    (-1.564, 0.03, None),
    (3.486, 0.671, (1.5352, 56.09)),  # 10
    (-3.796, 0.532, None),
    (-1.523, 0.25, (1.5352, 56.09)),
    (4.816, 0.211, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.8062, 9.9545e-03, -3.3216e-02, -3.1063e-02, 3.2375e-02, 2.2555e-02, -7.0554e-02, 3.8086e-02),
    3: (-5.4608, -8.39e-03, -1.9233e-02, -6.6341e-02, 8.4812e-02, -5.1447e-02, 8.1635e-03, 7.1933e-03),
    4: (-4.3572, 5.0969e-02, 2.1366e-02, -3.3977e-02, 2.5634e-02, -4.5259e-03, 1.8089e-03, -2.6575e-03),
    5: (12.65, -2.754e-02, 7.8548e-03, 1.9615e-02, -4.4393e-02, 3.6902e-02, -1.806e-02, 2.3772e-03),
    6: (0.17742, -1.8317e-01, 1.2384e-03, 4.4047e-02, -7.6062e-02, 1.3169e-02, 7.3274e-02, -4.2774e-02),
    7: (-158.54, -1.553e-01, 5.9799e-02, -1.5481e-02, 3.2644e-03, 3.7094e-03, -8.8451e-04, 8.3737e-06),
    8: (1.8064, 4.4767e-02, -8.9372e-03, 2.0007e-02, 1.0588e-03, -2.3319e-03, -4.1444e-04, 3.9316e-04),
    9: (-2.5598, -3.8631e-02, 1.2801e-02, 5.1673e-03, -1.0995e-03, 1.1972e-04, 2.8201e-04, -9.6178e-05),
    10: (-0.34859, -4.6112e-02, 1.8599e-03, 1.2165e-03, -2.2848e-04, -6.7343e-05, -1.4865e-06, 4.4874e-07),
    11: (0.1388, 6.6169e-03, 4.6877e-03, -1.2164e-04, -1.4817e-04, -3.7077e-05, -1.4564e-06, 1.3972e-06),
    12: (-2.672, -2.4275e-02, 6.2029e-03, 5.9153e-04, -9.5983e-05, -1.2754e-05, -1.3948e-06, 5.4043e-07),
    13: (-0.56913, -2.7619e-02, 2.3272e-03, -3.75e-05, -9.8058e-06, -3.1092e-06, 9.1304e-09, 4.1169e-08),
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
