"""US10962741B2/embodiment-1: miniature camera lens, 6 elements, 3.671 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.671 / 2.2
HALF_FIELD = 38.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.804, 0.215, (1.8929, 20.36)),
    (1.338, 0.035, None),
    (1.423, 0.52, (1.5445, 55.99)),
    (7.061, 0.117, None),  # 5
    (1.875, 0.228, (1.64, 60.08)),
    (2.343, 0.379, None),
    (-4.591, 0.363, (1.5352, 56.09)),
    (-2.348, 0.395, None),
    (-0.868, 0.245, (1.6613, 20.37)),  # 10
    (-1.103, 0.035, None),
    (1.819, 1.031, (1.5352, 56.09)),
    (1.325, 0.825, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.80387, -1.1156e-01, 6.4089e-02, -6.3424e-02, -2.3795e-02, 3.6066e-02, 1.0742e-01, -1.0716e-01),
    3: (-2.7848, -1.4213e-01, 1.9007e-01, -6.0765e-02, -3.0568e-01, 1.8906e-01, 5.8541e-01, -5.3708e-01),
    4: (0.95802, -2.5411e-01, 2.5782e-01, -2.3733e-01, -1.4076e-01, 1.7118e-01, 1.9564e-01, -2.2914e-01),
    5: (-350.0, -1.0985e-01, 3.426e-03, 2.2395e-02, -2.4184e-03, -7.5755e-02, -9.1805e-02, 2.01e-01),
    6: (-3.4147, -1.845e-01, 2.7022e-02, -6.6609e-02, 1.8043e-02, 1.1289e-04, -6.2821e-02, 1.3545e-01),
    7: (-0.40438, -8.4382e-02, -1.0723e-01, 3.6521e-02, 7.529e-02, -7.8189e-02, -1.2063e-01, 1.2147e-01),
    8: (0.0, -1.717e-01, 3.8476e-02, -5.1792e-02, -1.2649e-02, 4.6747e-02, 5.8678e-02, -1.0978e-01),
    9: (3.3072, -1.418e-01, 3.5357e-02, 3.3781e-02, -1.0856e-02, 6.0547e-03, 9.5826e-03, 1.6603e-02),
    10: (-4.9989, -8.8514e-02, -1.0818e-02, -1.5015e-02, 9.0871e-03, 2.7573e-03, -2.801e-03, -1.0603e-03),
    11: (-4.2962, -3.6851e-03, -3.0386e-02, 2.7878e-03, 2.8755e-03, 1.2339e-03, 4.4768e-04, -3.4364e-04),
    12: (-15.969, -1.0757e-01, 1.8795e-02, 2.9647e-04, -5.4781e-05, -3.3017e-05, -1.6551e-05, 3.7743e-06),
    13: (-6.3148, -4.1645e-02, 8.5577e-03, -1.3762e-03, 8.0527e-05, -8.0395e-07, -7.2162e-08, -1.0033e-08),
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
