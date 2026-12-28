"""US11106007B2/embodiment-3: miniature camera lens, 6 elements, 4.466 mm, f/3.65. RayOptics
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
EPD = 4.466 / 3.65
HALF_FIELD = 25.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.403, None),  # 1: stop
    (1.734, 0.313, (1.5444, 55.82)),
    (1.748, 0.148, None),
    (-2.827, 0.479, (1.661, 20.53)),
    (-2.825, 0.103, None),  # 5
    (-20.32, 0.532, (1.5444, 55.82)),
    (5.094, 0.073, None),
    (-4.748, 0.225, (1.661, 20.53)),
    (18.611, 0.011, None),
    (1.849, 0.599, (1.5444, 55.82)),  # 10
    (-1.305, 0.414, None),
    (1.392, 0.28, (1.5444, 55.82)),
    (0.673, 0.597, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 2.16, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.2362, 1.1008e+00, -2.6778e+01, 2.8799e+02, -1.7627e+03, 6.5879e+03, -1.5382e+04, 2.1945e+04, -1.7525e+04, 6.0153e+03),
    3: (-45.312, -8.5595e-01, 1.4701e+01, -9.2174e+01, 4.4064e+02, -1.9218e+03, 6.3657e+03, -1.3458e+04, 1.5531e+04, -7.1917e+03),
    4: (-16.215, -1.1386e+00, 1.2807e+01, 3.4392e-01, -6.6194e+02, 4.7568e+03, -1.676e+04, 3.2696e+04, -3.3451e+04, 1.3814e+04),
    5: (-21.69, 4.3619e-01, -5.6891e+00, 8.5108e+01, -6.315e+02, 2.5771e+03, -6.3568e+03, 9.5278e+03, -8.0404e+03, 2.9497e+03),
    6: (-250.14, -1.14e-01, 1.8396e-01, -2.6923e+01, 4.2015e+02, -2.8614e+03, 1.0023e+04, -1.9154e+04, 1.8993e+04, -7.6339e+03),
    7: (-439.03, -1.0139e+00, 2.5106e+00, -7.3259e+00, -2.4753e+01, 2.4951e+02, -7.9902e+02, 1.3054e+03, -1.0909e+03, 3.6886e+02),
    8: (21.419, -7.7028e-01, -3.0754e+00, 3.8692e+01, -2.2894e+02, 8.3237e+02, -1.8705e+03, 2.5066e+03, -1.8266e+03, 5.5535e+02),
    9: (-8653.2, -6.4899e-01, 2.9383e-01, 1.2126e+00, -3.9111e+00, 1.0856e+01, -2.4299e+01, 3.1491e+01, -2.0386e+01, 5.1407e+00),
    10: (-78.921, 4.6884e-01, -3.38e+00, 9.2654e+00, -1.5443e+01, 1.5454e+01, -8.06e+00, 1.17e+00, 6.3147e-01, -2.0799e-01),
    11: (-6.1448, -4.0058e-01, 1.9957e+00, -7.7277e+00, 1.7696e+01, -2.5316e+01, 2.2747e+01, -1.2347e+01, 3.6811e+00, -4.6237e-01),
    12: (-14.567, -6.5507e-01, 1.0918e+00, -1.6235e+00, 2.7886e+00, -3.7817e+00, 3.3063e+00, -1.7323e+00, 4.9547e-01, -5.9511e-02),
    13: (-3.1837, -5.5722e-01, 1.3506e+00, -2.3106e+00, 3.1453e+00, -3.1026e+00, 2.0256e+00, -8.0951e-01, 1.7762e-01, -1.6287e-02),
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
