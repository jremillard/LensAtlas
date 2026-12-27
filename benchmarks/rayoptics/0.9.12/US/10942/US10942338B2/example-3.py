"""US10942338B2/example-3: wide-angle lens, 5 elements, 1.88 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.88 / 2.3
HALF_FIELD = 55.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.2481, (1.535, 55.66)),  # 1
    (4.7974, 0.4864, None),
    (0.0, 0.0756, None),  # 3: stop
    (0.0, 0.6091, (1.544, 55.86)),
    (-1.1558, 0.05, None),  # 5
    (3.0825, 0.2439, (1.661, 20.37)),
    (1.8028, 0.2962, None),
    (-2.7778, 0.8339, (1.535, 55.66)),
    (-0.6164, 0.0835, None),
    (2.2275, 0.4123, (1.661, 20.37)),  # 10
    (0.626, 0.311, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.585, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.059552e-01, -3.224134e-01, 2.30228e-01, -4.743223e-02, -6.401284e-02, 2.631158e-02, 0.0),
    2: (0.0, 5.503921e-01, 2.184241e-01, -2.81511e+00, 8.605305e+00, -1.189825e+01, 6.288743e+00, 0.0),
    4: (0.0, -1.290856e-01, -2.945636e-01, 3.529981e-01, -4.686549e+00, -1.75494e-11, 0.0, 0.0),
    5: (0.0, -3.540881e-02, -4.234039e-01, 1.969118e+00, -7.414402e+00, 1.335492e+01, -1.773782e+01, 9.567404e+00),
    6: (0.0, -2.45956e-01, -1.462461e-01, 9.258197e-01, -2.428746e+00, 2.869132e+00, -1.633924e+00, 0.0),
    7: (0.0, -2.204086e-01, 4.549858e-02, 5.741983e-03, -8.750047e-02, 2.592506e-02, -9.325691e-03, 0.0),
    8: (0.0, 2.020024e-01, -2.392408e-02, -1.934852e-02, -2.396617e-03, -4.570524e-03, 8.177319e-03, -8.888745e-04),
    9: (-3.126439, -1.368117e-01, 5.011033e-02, 2.856037e-02, 2.045263e-02, -2.645529e-03, -3.052112e-03, -7.328891e-04),
    10: (0.0, -2.353418e-01, -5.806997e-03, 7.79133e-03, -1.55184e-03, -1.325272e-03, 6.260107e-04, 1.526873e-04),
    11: (-5.026717, -9.658245e-02, 1.863431e-02, -8.691693e-04, -7.186789e-04, 5.086275e-05, 4.546487e-06, 2.36293e-06),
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
