"""US10222593B1/embodiment-3: miniature camera lens, 6 elements, 3.764 mm, f/2.18. RayOptics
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
EPD = 3.764 / 2.18
HALF_FIELD = 38.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (3.407, 0.23, (1.5352, 56.09)),
    (1.336, 0.042, None),
    (0.978, 0.28, (1.5533, 71.68)),
    (2.203, 0.271, None),  # 5
    (1.789, 0.23, (1.8052, 25.46)),
    (1.43, 0.211, None),
    (7.141, 0.731, (1.5352, 56.09)),
    (-1.872, 0.676, None),
    (-2.078, 0.354, (1.6713, 19.24)),  # 10
    (-4.041, 0.313, None),
    (1.235, 0.615, (1.5352, 56.09)),
    (1.028, 0.536, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.8016, -3.5418e-02, 5.4881e-02, 3.9702e-02, 3.6116e-02, -1.953e-01, 1.9436e-01, -4.3876e-02),
    3: (-6.9762, -3.2337e-01, 2.6575e-01, 3.1969e-01, -4.7712e-01, -6.4835e-02, 3.6385e-01, -7.3133e-02),
    4: (-0.10013, -5.1669e-01, 2.3368e-01, -2.1222e-01, -1.7e-01, 9.3474e-02, 1.9165e-01, -2.2846e-01),
    5: (1.6647, 1.2064e-01, -3.6899e-01, 1.1056e-01, 4.2324e-02, -9.4184e-03, -6.6536e-02, 1.2844e-02),
    6: (-0.9934, -2.4884e-01, 1.2617e-01, -4.691e-03, -2.1623e-03, -6.5842e-03, -1.7726e-03, 1.1109e-03),
    7: (-0.78253, -2.8882e-01, 1.8527e-01, -5.2217e-02, 6.4576e-04, -2.2735e-03, 3.9314e-03, -9.5036e-04),
    8: (-11.816, -1.4706e-02, -6.9127e-04, 3.5497e-02, -1.3923e-02, -6.357e-03, 2.22e-03, 7.546e-04),
    9: (-1.007, -5.3649e-03, -1.6938e-02, 1.4825e-02, 3.4814e-03, -4.1806e-04, 1.4536e-04, -9.3055e-05),
    10: (-20.536, -2.8233e-02, 6.5484e-03, 6.7617e-04, 9.3281e-04, 1.6309e-04, -1.4494e-04, 8.7382e-06),
    11: (1.1113, 3.0556e-02, -1.1149e-02, 4.7126e-03, -1.134e-04, 3.0577e-05, 3.9004e-05, -1.5528e-05),
    12: (-5.4389, -9.85e-02, 1.7295e-02, -3.0053e-03, 1.0964e-04, 7.1989e-05, 1.4961e-05, -3.5491e-06),
    13: (-3.6846, -5.7679e-02, 1.3089e-02, -2.0803e-03, 9.7619e-05, 1.5664e-05, -2.2339e-06, 6.7198e-08),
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
