"""US11435556B2/table-13: miniature camera lens, 6 elements, 6.444 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 6.444 / 2.6
HALF_FIELD = 22.555

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.587, None),  # 1: stop
    (1.444, 0.635, (1.5264, 76.86)),
    (2.657, 0.054, None),
    (2.974, 0.501, (1.5444, 55.82)),
    (42.181, 0.119, None),  # 5
    (-21.008, 0.23, (1.661, 20.53)),
    (5.049, 0.183, None),
    (4.071, 0.23, (1.5444, 55.82)),
    (1.999, 1.199, None),
    (-13.184, 0.384, (1.661, 20.53)),  # 10
    (-7.012, 0.91, None),
    (-3.064, 0.523, (1.5346, 55.69)),
    (-11.923, 0.392, None),
    (0.0, 0.2, (1.5168, 64.17)),
    (0.0, 0.125, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.58735, -1.5951e-02, 6.4758e-02, -8.7183e-02, 5.971e-02, -7.7619e-03, -3.4104e-03, -7.9388e-04),
    3: (-52.936, -1.8752e-01, 2.701e-01, -8.0383e-03, 5.7828e-02, -1.6346e-02, -1.0757e-01, 4.902e-02),
    4: (-83.033, -1.6198e-01, 2.1493e-01, 2.4395e-01, -1.6458e-01, -1.2721e-01, 1.1959e-01, -2.9456e-02),
    5: (88.973, -2.0238e-02, 1.5785e-01, -1.7113e-01, -8.4836e-02, 1.9489e-01, -5.0174e-02, -2.0048e-02),
    6: (-995.0, 6.2389e-02, -1.4119e-01, 1.6484e-01, 1.8893e-01, -6.2864e-01, 6.4765e-01, -2.5149e-01),
    7: (-460.0, 3.1586e-01, -1.1649e+00, 2.6461e+00, -1.1127e+00, -5.1329e+00, 9.9085e+00, -5.4617e+00),
    8: (18.948, -3.411e-01, -4.4705e-02, 1.1232e+00, -2.6819e+00, 3.2308e+00, -1.6878e+00, -1.1472e-01),
    9: (-18.355, 4.2511e-02, -1.2228e-01, 2.1305e-01, 2.1502e-01, -9.5578e-01, 8.8608e-01, -2.7433e-01),
    10: (-90.001, -6.999e-02, -3.0235e-02, 3.0813e-02, -1.6014e-02, -2.1742e-03, 4.7677e-03, -9.0683e-04),
    11: (16.295, -6.0434e-02, -4.7513e-03, 1.7077e-03, 3.5338e-03, -3.7098e-03, 1.0362e-03, 2.5211e-05),
    12: (-0.17823, -9.8986e-02, 5.7568e-02, -1.0346e-02, -4.8599e-04, 4.0287e-04, -3.8937e-05, 4.8772e-07),
    13: (-555.28, -1.6739e-01, 7.8183e-02, -1.7154e-02, 7.6111e-04, 4.3973e-04, -9.6817e-05, 6.5975e-06),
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
