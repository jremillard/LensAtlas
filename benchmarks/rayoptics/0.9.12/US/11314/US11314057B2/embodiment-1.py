"""US11314057B2/embodiment-1: miniature camera lens, 6 elements, 3.262 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.262 / 1.9
HALF_FIELD = 39.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.221, None),  # 1: stop
    (1.73, 0.565, (1.5457, 55.95)),
    (2.405, 0.039, None),
    (2.645, 0.199, (1.6664, 20.4)),
    (2.565, 0.16, None),  # 5
    (11.945, 0.35, (1.5457, 55.95)),
    (11.798, 0.089, None),
    (21.279, 0.219, (1.6664, 20.4)),
    (7.178, 0.107, None),
    (-14.775, 0.596, (1.5457, 55.95)),  # 10
    (-1.113, 0.984, None),
    (-12.98, 0.203, (1.5137, 56.26)),
    (1.712, 0.348, None),
    (0.0, 0.21, (1.5183, 64.17)),
    (0.0, 0.431, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.12614, 1.6394e-04, 4.7775e-02, -1.3474e-01, 3.3155e-01, -3.8717e-01, 2.2287e-01, -3.2178e-02),
    3: (-21.162, -1.7382e-01, 4.338e-01, -4.5212e-01, 4.7808e-01, -2.2228e-01, -1.6616e-01, -2.5923e-01),
    4: (-8.0834, -3.4119e-01, 6.8154e-01, -4.295e-01, -3.1921e-02, 3.8611e-02, -2.2083e-01, -8.826e-02),
    5: (-1.3939, -1.4083e-01, 5.8737e-01, -9.1157e-01, 1.461e+00, -2.2435e+00, 1.8046e+00, -4.2331e-01),
    6: (202.12, -1.4078e-01, -7.0794e-02, 2.59e-01, -1.0921e+00, 1.4966e+00, -1.1906e+00, -2.844e-01),
    7: (48.382, -2.4644e-01, -2.6544e-01, 1.2593e+00, -2.8124e+00, 2.5904e+00, -1.1133e+00, 1.0575e-01),
    8: (-379.32, -4.4377e-01, 1.2896e-01, 1.3267e-01, 4.7162e-01, -2.113e+00, 2.0896e+00, -5.6553e-01),
    9: (28.435, -2.7982e-01, 2.3468e-02, 3.1939e-01, -4.2062e-01, 1.8024e-01, -2.6259e-02, 1.5089e-03),
    10: (114.83, -1.6871e-02, -8.3754e-02, -5.3207e-02, 3.2511e-01, -3.8424e-01, 1.6128e-01, -1.7645e-02),
    11: (-1.6226, -4.0758e-02, -1.7795e-02, -9.9979e-02, 1.5065e-01, -9.2708e-02, 1.9945e-02, 4.4519e-04),
    12: (28.53, -2.8036e-01, 1.0833e-01, 2.1913e-03, -1.5977e-02, 4.4e-03, -4.6727e-04, 1.4613e-05),
    13: (-7.6483, -1.8036e-01, 1.0762e-01, -4.5041e-02, 1.3634e-02, -2.6832e-03, 2.7417e-04, -9.3092e-06),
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
