"""US9110271B2/example-3: miniature camera lens, 7 elements, 6.78 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 6.78 / 2.41
HALF_FIELD = 41.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.13, None),  # 1: stop
    (5.019, 0.774, (1.5438, 55.57)),
    (-6.745, 0.068, None),
    (8.549, 0.532, (1.6349, 23.97)),
    (3.069, 0.7, None),  # 5
    (286.557, 0.886, (1.5346, 56.16)),
    (-8.403, 0.053, None),
    (7.117, 0.6, (1.6349, 23.97)),
    (5.614, 0.651, None),
    (-3.969, 1.097, (1.5346, 56.16)),  # 10
    (-1.906, 0.053, None),
    (11.711, 0.67, (1.6349, 23.97)),
    (4.996, 0.529, None),
    (6.2287, 1.042, (1.5346, 56.16)),
    (2.4479, 0.8, None),  # 15
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.641, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.763e-03, -3.872e-03, 4.45e-04, -1.92e-04, 0.0, 0.0, 0.0),
    3: (0.0, 6.959e-03, -5.264e-03, 4.64e-04, -8.594e-05, 0.0, 0.0, 0.0),
    4: (0.0, -3.606e-03, 5.475e-03, -1.164e-03, 1.225e-04, 0.0, 0.0, 0.0),
    5: (0.0, -2.401e-02, 9.046e-03, -1.964e-03, 1.736e-04, 0.0, 0.0, 0.0),
    6: (0.0, 1.186e-03, -2.126e-03, 4.475e-05, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, 8.779e-03, -2.563e-03, -1.037e-04, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.347e-02, 9.691e-04, -1.584e-04, -5.195e-06, 0.0, 0.0, 0.0),
    9: (0.0, -1.794e-02, 1.66e-03, -1.751e-04, 6.551e-06, 0.0, 0.0, 0.0),
    10: (0.0, 5.886e-04, 1.859e-03, -3.802e-05, -4.465e-06, 0.0, 0.0, 0.0),
    11: (-2.633, -1.181e-02, 1.9e-03, 1.326e-04, -1.209e-05, -8.523e-07, 5.879e-08, 0.0),
    12: (0.0, 4.673e-04, -6.221e-04, 1.822e-05, -2.795e-06, 1.742e-07, 0.0, 0.0),
    13: (0.0, -5.65e-03, -1.948e-04, 9.028e-06, -1.947e-07, 2.122e-08, -8.13e-10, 0.0),
    14: (0.0, -1.406e-02, 5.627e-04, 6.413e-06, -9.378e-07, 1.374e-08, 2.642e-10, -5.954e-12),
    15: (-5.411, -8.527e-03, 4.941e-04, -2.174e-05, 5.371e-07, -5.955e-09, 3.567e-11, 0.0),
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
