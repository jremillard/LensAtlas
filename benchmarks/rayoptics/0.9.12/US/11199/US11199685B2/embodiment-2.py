"""US11199685B2/embodiment-2: miniature camera lens, 7 elements, 4.268 mm, f/1.66. RayOptics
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
EPD = 4.268 / 1.66
HALF_FIELD = 39.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.449, None),  # 1: stop
    (1.902, 0.551, (1.5441, 55.93)),
    (2.794, 0.175, None),
    (3.438, 0.212, (1.8032, 46.38)),
    (8.924, 0.089, None),  # 5
    (6.461, 0.228, (1.6713, 19.24)),
    (3.156, 0.435, None),
    (27.248, 0.541, (1.5441, 55.93)),
    (-4.877, 0.126, None),
    (-2.252, 0.344, (1.6354, 23.97)),  # 10
    (-3.206, 0.266, None),
    (2.239, 0.527, (1.5441, 55.93)),
    (3.062, 0.588, None),
    (3.601, 0.545, (1.5348, 55.69)),
    (1.755, 0.4, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.265, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.35202, -1.0704e-02, 6.405e-03, -1.6396e-02, 1.1823e-02, -4.4596e-03, 0.0, 0.0),
    3: (-5.2496, 4.9622e-03, -1.4726e-02, -8.6931e-03, 1.2023e-03, 1.6533e-03, 0.0, 0.0),
    4: (-10.0, -2.4643e-02, -1.7433e-02, -4.5556e-02, 5.2488e-02, -1.3e-02, 0.0, 0.0),
    5: (10.0, -9.3591e-02, 7.324e-02, -8.1031e-02, 5.6236e-02, -1.4358e-02, 0.0, 0.0),
    6: (10.0, -1.1432e-01, 1.7852e-01, -1.3622e-01, 4.2662e-02, -4.3196e-03, 0.0, 0.0),
    7: (2.8238, -5.575e-02, 8.9163e-02, -5.7598e-02, -1.9126e-02, 4.2115e-02, -1.7619e-02, 2.8644e-03),
    8: (10.0, -4.1746e-02, 4.0151e-02, -1.1633e-01, 1.6248e-01, -1.3525e-01, 5.5674e-02, -8.0245e-03),
    9: (-11.293, -3.6259e-02, 8.0004e-02, -2.0825e-01, 2.2198e-01, -1.2609e-01, 3.7724e-02, -4.657e-03),
    10: (-0.1477, 6.2322e-02, 1.0548e-02, -1.2793e-01, 1.6233e-01, -8.4722e-02, 2.0776e-02, -2.0162e-03),
    11: (1.8043, 8.5114e-03, -3.8535e-02, 3.8444e-02, -1.5613e-02, 6.1065e-03, -1.6967e-03, 1.8605e-04),
    12: (-0.85924, -3.1214e-02, -3.1143e-02, 1.8538e-02, -8.9623e-03, 2.5627e-03, -3.4201e-04, 1.6701e-05),
    13: (-4.7659, 4.4534e-02, -4.0913e-02, 1.2854e-02, -1.9961e-03, 1.2464e-04, 2.0011e-06, -3.9304e-07),
    14: (-6.3433, -1.3489e-01, 3.6022e-02, 1.6939e-03, -2.3398e-03, 4.2679e-04, -3.2748e-05, 9.4197e-07),
    15: (-0.74591, -1.6168e-01, 5.3821e-02, -1.4577e-02, 2.6725e-03, -3.0449e-04, 1.9129e-05, -5.0412e-07),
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
