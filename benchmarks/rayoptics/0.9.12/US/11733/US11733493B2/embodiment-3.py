"""US11733493B2/embodiment-3: miniature camera lens, 5 elements, 3.427 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.427 / 2.4
HALF_FIELD = 42.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (1.54, 0.498, (1.5444, 55.82)),
    (7.76, 0.172, None),
    (27.576, 0.198, (1.661, 20.53)),
    (3.908, 0.31, None),  # 5
    (13.031, 0.454, (1.5444, 55.82)),
    (38.962, 0.488, None),
    (-34.379, 0.682, (1.5346, 55.69)),
    (-1.014, 0.163, None),
    (4.437, 0.403, (1.5346, 55.69)),  # 10
    (0.739, 0.389, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.513, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.214, 3.1663e-02, 2.687e-01, -2.5783e+00, 1.4865e+01, -5.345e+01, 1.2014e+02, -1.6433e+02, 1.2487e+02, -4.0498e+01),
    3: (94.058, -7.3308e-02, 2.5478e-01, -3.7706e+00, 2.6671e+01, -1.1775e+02, 3.2076e+02, -5.2896e+02, 4.8425e+02, -1.8969e+02),
    4: (-17054.0, 2.0955e-02, -3.9567e-01, 2.4523e+00, -1.0628e+01, 3.0908e+01, -6.0834e+01, 7.7341e+01, -5.7127e+01, 1.86e+01),
    5: (-3.7054, -2.533e-02, 4.0135e-01, -1.8413e+00, 7.378e+00, -2.0269e+01, 3.6199e+01, -3.9786e+01, 2.4451e+01, -6.4111e+00),
    6: (161.5, -1.474e-01, -7.1213e-02, 7.8252e-01, -3.5834e+00, 9.4101e+00, -1.5631e+01, 1.6022e+01, -9.3233e+00, 2.377e+00),
    7: (481.39, -1.1736e-01, -4.5249e-02, 2.1987e-01, -7.13e-01, 1.3953e+00, -1.7689e+00, 1.3823e+00, -6.0515e-01, 1.1383e-01),
    8: (237.56, 3.6142e-02, -6.0342e-02, 1.3805e-02, 6.3363e-03, 4.2511e-03, -1.3352e-02, 8.0428e-03, -1.9419e-03, 1.689e-04),
    9: (-4.6297, -1.4788e-02, -2.3448e-03, -4.6745e-02, 7.4044e-02, -4.7199e-02, 1.7007e-02, -3.7252e-03, 4.6567e-04, -2.534e-05),
    10: (-173.33, -1.3392e-01, -3.8564e-02, 6.98e-02, -3.0028e-02, 6.8582e-03, -9.3738e-04, 7.6944e-05, -3.4979e-06, 6.7485e-08),
    11: (-4.5261, -1.1751e-01, 6.1754e-02, -2.5149e-02, 7.3299e-03, -1.4819e-03, 1.9681e-04, -1.6074e-05, 7.2931e-07, -1.416e-08),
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
