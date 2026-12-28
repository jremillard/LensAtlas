"""US9134506B2/example-4: miniature camera lens, 5 elements, 3.21 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 3.21 / 2.5
HALF_FIELD = 42.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.177, 0.434, (1.544, 55.6)),
    (-12.862, 0.028, None),
    (-4.401, 0.25, (1.638, 23.3)),
    (5.038, 0.203, None),  # 5
    (5.616, 0.341, (1.535, 56.1)),
    (4.858, 0.232, None),
    (-2.967, 0.371, (1.544, 55.6)),
    (-0.986, 0.444, None),
    (-4.108, 0.277, (1.544, 55.6)),  # 10
    (1.332, 0.2, None),
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.629, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9963, 2.147e-02, -1.055e-01, 1.377e-01, -1.386e+00, 0.0, 0.0, 0.0),
    3: (0.0, -7.605e-02, -1.713e-01, 6.746e-03, -1.043e+00, 1.136e+00, 0.0, 0.0),
    4: (0.0, 2.247e-01, 2.315e-01, -2.535e-01, -9.557e-01, 2.582e+00, 0.0, 0.0),
    5: (0.0, 2.898e-01, 4.143e-01, -4.867e-01, 2.994e-01, 1.775e+00, -1.444e+00, 0.0),
    6: (0.0, -3.181e-01, 1.64e-01, 2.458e-01, -2.798e-01, -3.295e-01, 1.067e-01, 9.332e-01),
    7: (4.184, -1.953e-01, -8.279e-02, 6.384e-02, -5.578e-02, 5.403e-02, 6.779e-02, -6.472e-02),
    8: (-21.32, 1.207e-01, -1.586e-01, -9.29e-02, 5.435e-02, -1.712e-02, 1.238e-02, 0.0),
    9: (-4.042, 6.813e-03, 1.551e-01, -1.83e-01, 8.572e-02, -1.331e-02, -3.064e-04, 0.0),
    10: (0.0, -2.238e-01, 7.239e-02, 4.467e-04, 4.196e-04, -2.731e-04, -1.032e-04, 0.0),
    11: (-12.22, -1.802e-01, 8.827e-02, -3.008e-02, 5.054e-03, -3.723e-04, 4.251e-05, -1.352e-05),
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
