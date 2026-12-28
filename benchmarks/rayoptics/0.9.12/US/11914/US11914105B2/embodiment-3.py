"""US11914105B2/embodiment-3: miniature camera lens, 5 elements, 2.749 mm, f/2.02. RayOptics
0.9.12.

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
EPD = 2.749 / 2.02
HALF_FIELD = 39.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.149, None),  # 1: stop
    (1.342, 0.549, (1.545, 55.81)),
    (4.106, 0.25, None),
    (3.33, 0.245, (1.661, 20.53)),
    (2.593, 0.175, None),  # 5
    (-2.961, 0.23, (1.661, 20.53)),
    (-8.747, 0.026, None),
    (30.241, 0.672, (1.545, 55.81)),
    (-0.843, 0.169, None),
    (2.659, 0.32, (1.545, 55.81)),  # 10
    (0.668, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.339, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.1824, -1.1048e-01, 5.4683e-01, -5.4765e+00, 2.5693e+01, -6.8886e+01, 9.5836e+01, -5.4612e+01, 0.0, 0.0),
    3: (-12.799, -9.6949e-02, -3.418e-01, 1.3419e+00, -6.8765e+00, 1.8249e+01, -2.5855e+01, 1.5319e+01, 0.0, 0.0),
    4: (-34.445, -1.7575e-01, -1.2568e+00, 7.3851e+00, -5.108e+01, 2.236e+02, -6.2594e+02, 1.0963e+03, -1.0698e+03, 4.4117e+02),
    5: (-57.21, 3.0762e-01, -2.3927e+00, 9.4154e+00, -2.9465e+01, 6.7325e+01, -1.0596e+02, 1.1493e+02, -8.2027e+01, 2.9956e+01),
    6: (4.8892, 1.1606e-02, -3.5699e-01, 6.8355e-01, 1.0205e+01, -3.3247e+01, 2.3202e+01, 4.2634e+01, -8.0045e+01, 3.8078e+01),
    7: (9.9994, 5.2827e-01, -4.4206e+00, 1.1288e+01, -7.9301e+00, -1.3484e+01, 3.3009e+01, -2.9346e+01, 1.2467e+01, -2.0913e+00),
    8: (38.822, 8.6993e-01, -5.3005e+00, 1.4338e+01, -2.1481e+01, 1.8347e+01, -7.406e+00, -6.0409e-01, 1.7368e+00, -4.7846e-01),
    9: (-1.0168, 5.3438e-01, -8.2335e-01, 1.0751e+00, -1.6606e+00, 2.3684e+00, -1.9983e+00, 9.2907e-01, -2.2959e-01, 2.4607e-02),
    10: (-86.999, -2.5383e-01, -1.5369e-01, 4.0933e-01, -3.0508e-01, 1.3525e-01, -4.0859e-02, 8.2501e-03, -9.811e-04, 5.0524e-05),
    11: (-4.8981, -2.6018e-01, 2.0254e-01, -1.0994e-01, 3.4163e-02, -2.3137e-03, -2.4346e-03, 9.2918e-04, -1.357e-04, 7.1554e-06),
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
