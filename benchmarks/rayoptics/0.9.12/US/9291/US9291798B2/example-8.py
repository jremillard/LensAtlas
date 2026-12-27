"""US9291798B2/example-8: miniature camera lens, 6 elements, 6.913 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.913 / 2.4
HALF_FIELD = 41.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (4.294, 1.184, (1.5438, 55.57)),
    (200.0, 0.471, None),
    (-26.106, 0.45, (1.6142, 25.58)),
    (7.243, 0.187, None),  # 5
    (6.633, 0.813, (1.5346, 56.16)),
    (-49.555, 0.704, None),
    (-3.935, 1.409, (1.5346, 56.16)),
    (-1.943, 0.045, None),
    (11.832, 0.799, (1.6142, 25.58)),  # 10
    (4.889, 0.618, None),
    (6.063, 1.239, (1.5346, 56.16)),
    (2.466, 0.7, None),
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.997, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.238e-03, -6.062e-04, 1.726e-04, -1.519e-04, 0.0, 0.0, 0.0),
    3: (0.0, -5.995e-03, -3.635e-03, 3.712e-04, -2.456e-04, 0.0, 0.0, 0.0),
    4: (0.0, -1.168e-02, -3.051e-03, 9.538e-06, -2.696e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.474e-02, 2.514e-03, -6.658e-04, 1.943e-05, 0.0, 0.0, 0.0),
    6: (0.0, -1.81e-02, 2.488e-03, -4.442e-04, 4.679e-05, 0.0, 0.0, 0.0),
    7: (0.0, -6.553e-03, 4.182e-04, -1.1e-04, 3.6e-05, 0.0, 0.0, 0.0),
    8: (0.0, -5.026e-03, 3.086e-03, -4.218e-05, -1.427e-05, 0.0, 0.0, 0.0),
    9: (-2.589, -1.322e-02, 1.712e-03, -7.045e-05, 5.363e-06, 1.73e-06, -1.92e-07, 0.0),
    10: (0.0, 4.201e-03, -1.337e-03, 1.06e-04, -6.562e-06, 1.86e-07, 0.0, 0.0),
    11: (0.0, -4.963e-03, -3.104e-04, 2.256e-05, -1.036e-06, 2.383e-08, -7.919e-11, 0.0),
    12: (0.0, -1.318e-02, 4.018e-04, 8.378e-06, -8.208e-07, 1.535e-08, 3.578e-10, -1.367e-11),
    13: (-4.863, -7.355e-03, 4.555e-04, -2.39e-05, 8.323e-07, -1.568e-08, 1.173e-10, 0.0),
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
