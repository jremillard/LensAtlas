"""US9195031B2/example-5: miniature camera lens, 5 elements, 3.81 mm, f/2.25. RayOptics 0.9.12.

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
EPD = 3.81 / 2.25
HALF_FIELD = 37.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.245, None),  # 1: stop
    (1.418, 0.572, (1.544, 55.57)),
    (-45.862, 0.064, None),
    (99.0, 0.23, (1.635, 23.97)),
    (2.74, 0.442, None),  # 5
    (15.65, 0.252, (1.635, 23.97)),
    (10.159, 0.266, None),
    (-2.611, 0.664, (1.544, 55.57)),
    (-0.888, 0.347, None),
    (-8.976, 0.291, (1.544, 55.57)),  # 10
    (1.331, 0.26, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.85, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-5.695, 2.404e-01, -1.913e-01, 1.639e-01, -7.624e-02, -6.214e-02, 0.0),
    3: (0.0, 7.778e-03, 8.253e-03, -2.85e-01, 3.857e-01, -3.106e-01, 1.027e-01),
    4: (0.0, 4.809e-02, -3.102e-02, 1.149e-01, -5.601e-01, 8.083e-01, -3.082e-01),
    5: (6.149, 7.564e-03, 8.44e-02, -2.866e-02, -2.116e-01, 3.133e-01, -3.644e-02),
    6: (0.0, -2.12e-01, -1.199e-01, 3.009e-01, -2.155e-01, 0.0, 0.0),
    7: (46.18, -1.886e-01, -4.828e-02, 1.149e-01, -4.127e-02, 1.093e-02, 0.0),
    8: (1.462, -9.911e-03, 8.133e-02, -1.575e-01, 1.969e-01, -9.893e-02, 1.693e-02),
    9: (-3.378, -1.238e-01, 1.459e-01, -8.49e-02, 4.023e-02, -1.075e-02, 8.891e-04),
    10: (0.0, -2.951e-03, -2.167e-02, 8.604e-03, -6.228e-04, -1.23e-04, 1.53e-05),
    11: (-10.08, -6.203e-02, 1.586e-02, -4.856e-03, 9.927e-04, -1.24e-04, 7.588e-06),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
