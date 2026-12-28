"""US11460674B2/embodiment-3: miniature camera lens, 5 elements, 3.527 mm, f/1.65. RayOptics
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
EPD = 3.527 / 1.65
HALF_FIELD = 39.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.42, None),  # 1: stop
    (1.375, 0.709, (1.5444, 55.82)),
    (9.721, 0.054, None),
    (-25.365, 0.214, (1.661, 20.53)),
    (6.262, 0.356, None),  # 5
    (-8.48, 0.24, (1.661, 20.53)),
    (-12.764, 0.332, None),
    (-6.881, 0.763, (1.5444, 55.82)),
    (-1.17, 0.338, None),
    (-19.652, 0.305, (1.5236, 55.69)),  # 10
    (1.177, 0.374, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.395, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.41524, -3.7323e-02, 1.5328e-01, -6.3382e-01, 1.3594e+00, -1.7131e+00, 1.1645e+00, -3.4574e-01),
    3: (17.013, -5.2328e-02, 1.2435e-01, -3.4207e-01, 8.0372e-01, -1.2113e+00, 8.8423e-01, -2.4608e-01),
    4: (-90.0, -6.5895e-05, 1.3459e-01, -1.4158e-01, 8.0212e-02, -4.1589e-02, 9.3035e-03, 3.7184e-02),
    5: (49.314, 5.0611e-02, 9.8079e-02, -6.2987e-01, 2.518e+00, -5.2303e+00, 5.3783e+00, -2.1354e+00),
    6: (57.157, -1.4283e-01, -2.4914e-01, 2.9905e-01, 9.0095e-02, -1.1366e+00, 1.303e+00, -4.0178e-01),
    7: (-89.997, -7.536e-02, -3.9032e-01, 9.9606e-01, -1.6982e+00, 1.7987e+00, -1.0992e+00, 3.3096e-01),
    8: (-90.016, 7.3501e-03, -1.2932e-01, 2.0409e-01, -1.8202e-01, 9.9163e-02, -3.4615e-02, 5.7585e-03),
    9: (-0.85942, 1.7733e-01, -2.0007e-01, 1.7198e-01, -5.11e-02, -5.7533e-03, 5.6584e-03, -7.9715e-04),
    10: (71.307, -3.1137e-01, 2.2365e-01, -8.6498e-02, 2.1981e-02, -3.6157e-03, 3.4488e-04, -1.427e-05),
    11: (-7.3654, -1.7113e-01, 1.1953e-01, -5.6957e-02, 1.7255e-02, -3.2347e-03, 3.3522e-04, -1.4383e-05),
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
