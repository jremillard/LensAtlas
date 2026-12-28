"""US11480759B2/embodiment-1: miniature camera lens, 5 elements, 3.013 mm, f/2.25. RayOptics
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
EPD = 3.013 / 2.25
HALF_FIELD = 43.255

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.196, None),  # 1: stop
    (1.004, 0.428, (1.5462, 55.82)),
    (3.563, 0.047, None),
    (-14.557, 0.21, (1.6668, 20.53)),
    (9.327, 0.21, None),  # 5
    (6.809, 0.21, (1.6668, 20.53)),
    (5.559, 0.389, None),
    (-4.083, 0.579, (1.5462, 55.82)),
    (-0.881, 0.196, None),
    (-2.398, 0.336, (1.5456, 56.03)),  # 10
    (1.322, 0.279, None),
    (0.0, 0.21, (1.5168, 64.16)),
    (0.0, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.070459, -1.2258e-01, 1.5336e+00, -1.1623e+01, 4.7446e+01, -1.1185e+02, 1.3868e+02, -7.4147e+01),
    3: (17.244, -3.4452e-01, 6.2577e-01, -6.7952e+00, 3.5062e+01, -8.0008e+01, 7.0934e+01, -1.4236e+01),
    4: (503.08, -2.3041e-02, -1.6195e+00, 2.5046e+01, -1.4877e+02, 5.022e+02, -8.8868e+02, 6.3791e+02),
    5: (-115.74, 1.5988e-01, -9.3752e-01, 1.9393e+01, -1.171e+02, 3.9638e+02, -7.0635e+02, 5.1242e+02),
    6: (65.023, -3.6714e-01, -1.4289e+00, 1.3915e+01, -7.1e+01, 1.9269e+02, -2.5751e+02, 1.1633e+02),
    7: (0.92237, -2.7929e-01, -1.5361e-01, 1.6559e+00, -6.5342e+00, 1.4457e+01, -1.6154e+01, 7.1283e+00),
    8: (9.2392, -1.1651e-01, -5.378e-03, 2.5248e-02, 3.2414e-03, -3.8625e-01, 5.5687e-01, -2.0013e-01),
    9: (-0.7822, 2.8001e-01, -4.489e-01, 7.0999e-01, -5.6074e-01, 2.3803e-01, -5.5036e-02, 5.8066e-03),
    10: (-2.385, -3.1058e-01, 4.1042e-01, -2.3971e-01, 8.0274e-02, -1.5785e-02, 1.6993e-03, -7.746e-05),
    11: (-13.821, -1.7837e-01, 1.4309e-01, -8.0089e-02, 2.774e-02, -5.8893e-03, 6.9869e-04, -3.4764e-05),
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
