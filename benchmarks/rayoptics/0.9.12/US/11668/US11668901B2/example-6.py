"""US11668901B2/example-6: wide-angle lens, 6 elements, 2.5 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 2.5 / 1.8
HALF_FIELD = 52.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.03, None),  # 1: stop
    (2.6952, 0.4499, (1.544, 55.86)),
    (-500.0, 0.0992, None),
    (-236.5491, 0.4213, (1.535, 55.66)),
    (-2.4152, 0.3264, None),  # 5
    (-0.7681, 0.2, (1.661, 20.37)),
    (-1.6067, 0.02, None),
    (7.8466, 0.5631, (1.544, 55.86)),
    (-1.4775, 0.02, None),
    (0.0, 0.2889, (1.614, 25.58)),  # 10
    (0.0, 0.1274, None),
    (0.9109, 0.3914, (1.535, 55.66)),
    (0.6369, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.3697, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.497389, -7.527715e-02, 2.319407e-02, -2.762643e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.220918e-01, -8.729089e-02, -6.155922e-01, 7.070838e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.512366e-01, -2.817847e-01, -1.869433e-01, -8.875539e-02, 4.416396e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-6.219467, -1.504052e-01, 1.138025e-02, -3.627602e-01, -4.029084e-01, 2.133227e+00, -2.637456e+00, 1.077927e+00, 0.0, 0.0),
    6: (-1.064692, 7.168343e-02, -7.631071e-01, 3.243245e+00, -6.825057e+00, 7.731701e+00, -4.665493e+00, 1.329231e+00, 0.0, 0.0),
    7: (0.0, -8.02963e-02, -3.797023e-01, 2.386234e+00, -4.836478e+00, 5.042076e+00, -2.735304e+00, 6.183892e-01, 0.0, 0.0),
    8: (33.60683, -5.054708e-01, 1.483371e+00, -2.528776e+00, 2.872815e+00, -2.285687e+00, 1.185696e+00, -3.492906e-01, 4.255337e-02, 0.0),
    9: (-3.721259, -1.270644e-01, 7.519021e-01, -1.70537e+00, 2.277352e+00, -1.864225e+00, 8.981698e-01, -2.325064e-01, 2.514587e-02, 0.0),
    10: (0.0, 9.60579e-01, -1.791143e+00, 1.923993e+00, -1.501562e+00, 9.104191e-01, -4.468369e-01, 1.593117e-01, -3.468565e-02, 3.449503e-03),
    11: (0.0, 1.288821e+00, -2.753188e+00, 3.316318e+00, -2.635934e+00, 1.385387e+00, -4.721497e-01, 9.963342e-02, -1.175503e-02, 5.896842e-04),
    12: (-1.879843, -2.477514e-01, 5.308238e-03, -1.109453e-01, 2.145576e-01, -1.394541e-01, 4.555319e-02, -8.13669e-03, 7.61719e-04, -2.935663e-05),
    13: (-3.336148, -1.049799e-01, -6.111112e-02, 9.174578e-02, -4.378499e-02, 1.103457e-02, -1.582184e-03, 1.219252e-04, -3.933179e-06, 1.801413e-09),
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
