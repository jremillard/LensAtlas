"""US11106017B2/embodiment-2: miniature camera lens, 6 elements, 3.573 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.573 / 2
HALF_FIELD = 39.045

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.675, 0.221, (1.671, 19.24)),
    (1.206, 0.046, None),
    (1.469, 0.53, (1.545, 55.99)),
    (11.087, 0.13, None),  # 5
    (2.343, 0.286, (1.545, 55.99)),
    (3.998, 0.501, None),
    (-3.716, 0.365, (1.762, 40.1)),
    (-2.394, 0.373, None),
    (-0.832, 0.241, (1.636, 23.97)),  # 10
    (-1.011, 0.03, None),
    (2.985, 0.94, (1.773, 49.6)),
    (1.72, 0.728, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4808, -1.221e-01, 6.7249e-02, -7.109e-02, -2.9155e-02, 9.0616e-03, 1.2647e-01, -9.1426e-02),
    3: (-2.5535, -1.3611e-01, 2.1618e-01, -2.2469e-01, -2.0296e-01, 2.9186e-01, 3.1356e-01, -3.5071e-01),
    4: (0.73843, -1.8633e-01, 1.7683e-01, -1.4311e-01, -2.0941e-01, 1.2219e-01, 3.7648e-01, -2.8472e-01),
    5: (-100.0, -1.7679e-01, 1.5019e-01, -1.0947e-01, 7.3645e-02, -2.147e-03, -1.4056e-01, 1.7884e-01),
    6: (-1.2685, -1.6483e-01, 1.3254e-02, 8.5498e-05, 2.5614e-02, 8.5052e-03, -8.3043e-02, 8.045e-02),
    7: (3.9946, -5.5716e-02, -9.7346e-02, -3.0881e-02, 1.2517e-01, -9.6452e-02, -7.8299e-02, 7.6631e-02),
    8: (0.0, -1.2476e-01, -4.5053e-03, -8.5712e-02, -1.8024e-02, 2.2373e-02, -3.116e-02, 3.0901e-02),
    9: (3.2138, -1.0473e-01, 1.5619e-02, 1.8441e-02, -2.7969e-02, -2.9083e-03, 6.2548e-03, 1.8283e-02),
    10: (-3.3265, -1.245e-01, 3.1034e-02, -3.5791e-02, -1.2084e-04, 1.4362e-02, -1.5418e-03, -2.0108e-03),
    11: (-3.2308, 1.1352e-02, -2.8669e-02, 7.1496e-03, 1.508e-03, 7.9186e-04, 2.3719e-04, -2.0186e-04),
    12: (-18.773, -9.8165e-02, 1.7695e-02, -1.4332e-04, 1.3801e-05, -1.5024e-05, -2.0637e-05, 3.7696e-06),
    13: (-9.4846, -4.2552e-02, 8.5318e-03, -1.4801e-03, 1.257e-04, -2.6917e-06, -4.0096e-07, 2.0256e-08),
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
