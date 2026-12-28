"""US11340434B2/embodiment-1: miniature camera lens, 6 elements, 3.088 mm, f/1.92. RayOptics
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
EPD = 3.088 / 1.92
HALF_FIELD = 41.695

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.076, None),  # 1: stop
    (-2.809, 0.206, (1.6781, 19.39)),
    (-2.376, 0.07, None),
    (-13.154, 0.249, (1.6682, 20.4)),
    (48.441, 0.02, None),  # 5
    (5.883, 0.428, (1.5462, 55.95)),
    (4.437, 0.048, None),
    (-14.022, 0.123, (1.6682, 20.4)),
    (8.375, 0.134, None),
    (4.958, 0.677, (1.5462, 55.95)),  # 10
    (-1.61, 1.599, None),
    (1.906, 0.307, (1.5142, 56.26)),
    (1.847, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 1.023, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.9282, 5.379683e-03, 2.01759646e-01, -1.06354037e-01, 1.44614314e-01, -3.71448275e-01, 4.32886388e-01, -1.60550388e-01),
    3: (-6.5939, 5.425412e-03, 3.7770381e-01, -4.42962363e-01, 4.64146998e-01, -1.86037058e-01, -2.99939611e-01, 3.76152474e-01),
    4: (-5701000000000000000.0, -1.29281066e-01, 1.31638395e-01, -3.60570486e-01, 1.38304354e-01, 1.28166893e-01, -2.4088324e-01, 1.32966843e-01),
    5: (526.03, -1.69259239e-01, 2.12590167e-01, -8.99756054e-01, 1.605799042e+00, -1.763620062e+00, 1.220900244e+00, -4.00346457e-01),
    6: (-437.68, 4.115762e-02, -2.0576747e-01, 3.74467144e-01, -8.72222947e-01, 1.524349453e+00, -1.393216915e+00, 4.95916182e-01),
    7: (-2492300000000000.0, -3.16434446e-01, -1.49033834e-01, 1.245674772e+00, -2.465182251e+00, 2.440640555e+00, -1.332673753e+00, 3.58207e-01),
    8: (-2669.1, -4.25825162e-01, 1.96875818e-01, 6.4143592e-02, 5.89338272e-01, -1.849215311e+00, 1.77715503e+00, -5.53484252e-01),
    9: (44.082, -2.11369597e-01, -7.9904139e-02, 4.08126787e-01, -4.50255983e-01, 2.44446932e-01, -4.7389916e-02, -2.619731e-03),
    10: (-614410000000000.0, -8.9272891e-02, -6.6887529e-02, -6.8010578e-02, 2.79470577e-01, -2.43738221e-01, 1.02526428e-01, -1.8002447e-02),
    11: (-0.73313, -3.0601062e-02, 4.1539276e-02, -1.12916279e-01, 1.20818028e-01, -6.576651e-02, 1.7823989e-02, -1.824333e-03),
    12: (-5946900000000000.0, -3.06720935e-01, 1.38478341e-01, -2.5792133e-02, -1.9820374e-02, 8.32e-03, 8.87e-04, -8.07e-04),
    13: (-8.5571, -1.62494483e-01, 1.08514091e-01, -4.8517408e-02, 1.3901862e-02, -2.45e-03, 2.4e-04, -1e-05),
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
