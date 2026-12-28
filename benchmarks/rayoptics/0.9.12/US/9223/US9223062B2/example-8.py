"""US9223062B2/example-8: miniature camera lens, 4 elements, 2.88 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.88 / 2.04
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.482, 0.664, (1.5438, 55.57)),
    (-3.7, 0.03, None),
    (-5.672, 0.3, (1.6142, 25.58)),
    (3.316, 0.438, None),  # 5
    (-3.21, 0.79, (1.5346, 56.16)),
    (-0.76, 0.042, None),
    (4.049, 0.456, (1.5346, 56.16)),
    (0.693, 0.4, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.472, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.443, -9.323e-02, 9.938e-02, -7.424e-01, 1.288e+00, -1.298e+00, 0.0, 0.0),
    3: (0.0, 4.145e-01, -2.681e+00, 5.531e+00, -5.699e+00, 2.194e+00, 0.0, 0.0),
    4: (0.0, 5.052e-01, -2.932e+00, 6.109e+00, -6.255e+00, 2.679e+00, 0.0, 0.0),
    5: (-2.349, 2.376e-01, -5.38e-01, 8.28e-01, -5.005e-01, 1.407e-01, 0.0, 0.0),
    6: (5.171, 1.332e-01, -3.095e-01, 5.975e-01, -1.107e+00, 1.524e+00, -1.165e+00, 3.814e-01),
    7: (-4.155, -1.932e-01, 1.213e-01, -8.208e-02, 5.938e-02, -4.85e-02, 6.635e-02, -2.551e-02),
    8: (0.0, -3.046e-01, 9.85e-02, 6.31e-03, -8.129e-04, -3.81e-03, 1.244e-03, -1.192e-04),
    9: (-4.974, -1.577e-01, 9.657e-02, -4.791e-02, 1.579e-02, -3.248e-03, 3.556e-04, -1.434e-05),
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
