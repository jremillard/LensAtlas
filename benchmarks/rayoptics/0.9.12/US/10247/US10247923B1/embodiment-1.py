"""US10247923B1/embodiment-1: miniature camera lens, 6 elements, 3.792 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.792 / 2.2
HALF_FIELD = 37.905

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.709, 0.235, (1.5352, 56.09)),
    (1.801, 0.03, None),
    (1.172, 0.265, (1.5449, 55.93)),
    (1.864, 0.255, None),  # 5
    (2.358, 0.266, (2.0018, 19.32)),
    (1.686, 0.107, None),
    (5.644, 0.708, (1.5352, 56.09)),
    (-2.28, 0.981, None),
    (-2.449, 0.34, (1.729, 54.04)),  # 10
    (-1.298, 0.038, None),
    (4.135, 0.639, (1.5352, 56.09)),
    (0.943, 0.626, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.1679, -1.5946e-02, 8.4723e-02, -7.0094e-02, 8.8e-02, 2.0032e-02, -2.8539e-02, 3.2077e-02),
    3: (-11.637, -2.1226e-01, 2.1225e-01, 2.1531e-01, -3.9241e-01, 4.5247e-02, 3.0216e-01, -6.8913e-03),
    4: (0.2302, -3.7345e-01, 1.7733e-01, -2.5019e-01, -1.5925e-01, 1.4272e-01, 2.2749e-01, -1.8684e-01),
    5: (1.0499, 1.3891e-01, -2.9268e-01, 5.0325e-03, 1.9963e-02, 4.3931e-02, -9.4167e-03, -3.7343e-02),
    6: (0.27569, -2.1105e-01, 8.3084e-02, -3.7855e-04, 5.3151e-03, -2.6965e-02, -2.2773e-02, 1.7917e-02),
    7: (-0.15599, -2.5732e-01, 1.2764e-01, -4.5276e-02, -5.0207e-03, -1.8935e-03, 3.0939e-03, 1.1412e-03),
    8: (-37.815, 2.8775e-02, -7.1905e-03, -1.4064e-02, 3.4236e-03, 4.8215e-03, 3.598e-04, -7.7022e-04),
    9: (-0.33409, -1.7325e-02, 3.0365e-03, -2.0616e-03, 6.5222e-04, 1.0861e-03, 7.3589e-04, 9.7573e-05),
    10: (-16.83, 1.1818e-02, -1.3966e-03, -2.2002e-03, 2.4962e-04, 1.6176e-04, -2.2029e-04, 3.3389e-05),
    11: (-5.9028, 1.9284e-02, -6.5829e-03, 5.1258e-03, -4.404e-04, -1.7336e-04, -2.6743e-05, 8.6946e-06),
    12: (-3.8042, -1.2571e-01, 2.0078e-02, 7.5377e-04, -3.8682e-05, 1.8186e-06, 4.3768e-06, -5.053e-06),
    13: (-5.082, -5.3501e-02, 1.2608e-02, -2.0493e-03, 1.1597e-04, 1.0247e-05, -2.1967e-06, 1.0448e-07),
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
