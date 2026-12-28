"""US10712534B2/embodiment-2: miniature camera lens, 6 elements, 3.945 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.945 / 2.2
HALF_FIELD = 44.975

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (2.16, 0.39, (1.5352, 56.09)),
    (7.616, 0.035, None),
    (4.249, 0.215, (1.6713, 19.24)),
    (3.603, 0.403, None),  # 5
    (-5.017, 0.232, (1.6713, 19.24)),
    (-31.835, 0.04, None),
    (10.397, 0.509, (1.729, 54.04)),
    (-9.949, 0.769, None),
    (8.136, 0.741, (1.5352, 56.09)),  # 10
    (-2.016, 0.817, None),
    (-2.071, 0.227, (1.8208, 42.71)),
    (6.995, 0.112, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.047842, 1.9023e-03, -1.5075e-04, -6.7061e-03, 4.1766e-03, -8.0364e-03, -3.0564e-03, 6.7534e-03),
    3: (9.3685, -3.1145e-02, -7.4376e-03, 1.9771e-02, -1.0107e-02, -5.7862e-03, 1.0551e-03, 8.9597e-03),
    4: (-15.812, -2.1149e-02, -1.3303e-02, 1.3572e-02, 1.4007e-02, 4.4737e-03, 5.0493e-05, -2.7096e-03),
    5: (2.7203, -4.2928e-02, -2.3074e-02, 5.4964e-03, 5.8428e-04, 8.2948e-03, 2.0998e-03, -3.6157e-03),
    6: (17.402, -9.2288e-03, -4.5699e-02, 9.4426e-03, -3.1358e-03, -7.9628e-03, 1.2677e-03, 1.03e-02),
    7: (266.23, -4.5296e-02, 2.8142e-02, 1.7452e-02, -1.1411e-02, 3.5465e-03, -4.2703e-03, 1.8067e-03),
    8: (27.228, -1.038e-01, 5.6402e-02, -3.347e-03, -3.0139e-03, 1.6503e-04, -1.1675e-04, 1.7735e-04),
    9: (-1.7, -6.8645e-02, 4.6531e-03, -3.1395e-03, 2.4391e-03, -7.3964e-04, 4.4294e-05, 2.7929e-04),
    10: (1.9816, -3.195e-02, 1.2013e-02, -4.4091e-03, 3.7304e-04, -3.864e-05, 9.0256e-06, 2.2853e-07),
    11: (-0.58289, 3.4796e-02, 6.1256e-03, -1.867e-03, 1.8873e-04, -7.1261e-06, 7.8675e-08, -4.1564e-08),
    12: (-4.189, -3.0394e-02, 5.651e-03, 1.1127e-04, -5.4373e-05, -5.252e-06, 1.3513e-06, -7.5542e-08),
    13: (3.6215, -3.7056e-02, 4.8799e-03, -3.4688e-04, -3.5508e-06, -1.735e-06, 5.7083e-07, -3.2604e-08),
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
