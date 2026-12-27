"""US11467373B2/embodiment-1: wide-angle lens, 4 elements, 1.232 mm, f/2.01. RayOptics 0.9.12.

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
EPD = 1.232 / 2.01
HALF_FIELD = 51.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.454, None),  # 1: stop
    (-2.547, 0.214, (1.6153, 25.94)),
    (2.242, 0.226, None),
    (4.496, 0.876, (1.5346, 55.69)),
    (123.556, 0.049, None),  # 5
    (0.621, 0.591, (1.5346, 55.69)),
    (-0.955, 0.04, None),
    (2.145, 0.258, (1.67, 19.39)),
    (0.554, 0.33, None),
    (0.0, 0.61, (1.5168, 64.17)),  # 10
    (0.0, 0.227, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-65.466, 1.7217e+00, -7.1013e+00, 5.7505e+01, -5.1135e+02, 3.3151e+03, -1.4003e+04, 3.6422e+04, -5.2972e+04, 3.2975e+04),
    3: (4.9711, 3.7563e+00, -3.3654e+01, 1.3132e+03, -3.0853e+04, 4.5348e+05, -4.1609e+06, 2.323e+07, -7.1853e+07, 9.4096e+07),
    4: (32.019, 4.3098e-01, 3.4667e+00, -2.9744e+02, 7.4932e+03, -1.0079e+05, 8.1228e+05, -4.1088e+06, 1.2719e+07, -1.8991e+07),
    5: (-188.23, -5.0785e+00, 3.3772e+01, -2.2963e+02, 1.2377e+03, -4.7314e+03, 1.2115e+04, -1.9734e+04, 1.8546e+04, -7.6863e+03),
    6: (-8.8354, 1.0156e-02, -2.0269e+00, 1.4194e+01, -6.4267e+01, 2.1713e+02, -4.9619e+02, 6.6369e+02, -4.4134e+02, 1.005e+02),
    7: (-0.6683, 2.3586e+00, -2.0524e+01, 1.1331e+02, -4.2641e+02, 1.1669e+03, -2.2711e+03, 2.8888e+03, -2.1052e+03, 6.627e+02),
    8: (-199.0, 3.6545e-01, -2.6116e+01, 2.1433e+02, -9.8895e+02, 2.995e+03, -6.0658e+03, 7.8464e+03, -5.8111e+03, 1.8657e+03),
    9: (-0.82584, -3.893e+00, 1.5607e+01, -4.851e+01, 1.1352e+02, -1.9827e+02, 2.4554e+02, -2.0007e+02, 9.5104e+01, -1.9848e+01),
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
