"""US11333852B2/embodiment-2: miniature camera lens, 6 elements, 4.35 mm, f/1.75. RayOptics 0.9.12.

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
EPD = 4.35 / 1.75
HALF_FIELD = 42.215

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.378, None),  # 1: stop
    (2.039, 0.557, (1.5467, 55.82)),
    (2.634, 0.309, None),
    (5.677, 0.178, (1.6781, 19.39)),
    (4.134, 0.221, None),  # 5
    (2.561, 0.493, (1.5467, 55.82)),
    (-5.709, 0.154, None),
    (-1.997, 0.219, (1.6516, 22.54)),
    (-5.062, 0.628, None),
    (1.851, 0.45, (1.6464, 23.54)),  # 10
    (1.953, 0.706, None),
    (1.597, 0.641, (1.5467, 55.82)),
    (1.326, 0.802, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.129, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.32025, 5.0748e-02, -1.3313e-01, 5.8e-02, 1.0875e-01, -1.2326e-01, 3.2957e-02, -8.3363e-03, 1.2706e-02, -4.4878e-03),
    3: (-47.609, 1.7269e-01, -1.8878e-01, -9.822e-02, 3.802e-01, -3.9824e-01, 2.4824e-01, -1.133e-01, 3.416e-02, -4.3152e-03),
    4: (-375.15, -2.2789e-01, 1.1922e-01, -9.8834e-02, 2.1099e-01, -5.1485e-01, 9.4299e-01, -8.922e-01, 4.0051e-01, -6.8432e-02),
    5: (-63.152, -2.5279e-01, 1.1504e-01, -2.0099e-01, 7.6339e-01, -1.2311e+00, 1.1443e+00, -6.3853e-01, 1.9616e-01, -2.5487e-02),
    6: (-36.416, 1.6895e-01, -3.2071e-01, 4.3115e-01, -9.4848e-01, 1.755e+00, -1.9933e+00, 1.3145e+00, -4.6429e-01, 6.7109e-02),
    7: (-26.844, 5.8064e-02, 9.4704e-02, -9.9361e-02, -3.195e-01, 7.2771e-01, -7.1029e-01, 3.8878e-01, -1.1695e-01, 1.5003e-02),
    8: (-4.9756, 2.4105e-02, 1.518e-01, -1.9135e-01, 1.6236e-01, -1.192e-01, 6.5765e-02, -2.3591e-02, 4.822e-03, -4.2381e-04),
    9: (3.7113, -3.838e-03, 4.9706e-02, 1.4344e-02, -4.6532e-02, 3.3488e-02, -1.2543e-02, 2.3539e-03, -1.4742e-04, -6.2729e-06),
    10: (-12.317, 6.6325e-02, -9.7195e-02, 9.2939e-02, -6.3398e-02, 2.8384e-02, -8.1322e-03, 1.429e-03, -1.4021e-04, 5.8915e-06),
    11: (-16.582, 4.5307e-02, -5.3493e-02, 3.9978e-02, -2.2516e-02, 8.3962e-03, -1.9943e-03, 2.8867e-04, -2.3152e-05, 7.892e-07),
    12: (-5.4723, -7.3063e-02, 1.7096e-02, -6.5855e-03, 2.1574e-03, -5.3424e-04, 9.3343e-05, -9.3644e-06, 4.2629e-07, -6.4014e-09),
    13: (-3.3234, -6.8481e-02, 2.7303e-02, -9.6741e-03, 2.3902e-03, -4.0516e-04, 4.6245e-05, -3.3666e-06, 1.4053e-07, -2.5764e-09),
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
