"""US9417432B2/example-5: miniature camera lens, 5 elements, 4.565 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 4.565 / 2.04
HALF_FIELD = 38.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.35, None),  # 1: stop
    (1.97, 0.652, (1.5438, 55.57)),
    (56.036, 0.075, None),
    (5.685, 0.226, (1.6349, 23.97)),
    (2.253, 0.532, None),  # 5
    (18.792, 0.661, (1.5346, 56.16)),
    (-14.836, 0.659, None),
    (-28.478, 0.6, (1.5348, 55.66)),
    (-1.786, 0.475, None),
    (-10.487, 0.5, (1.5348, 55.66)),  # 10
    (1.618, 0.32, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.645, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 4.418e-03, 7.098e-03, -1.519e-02, 1.917e-02, -7.374e-03, 0.0, 0.0),
    3: (0.0, -4.897e-02, 1.12e-01, -8.796e-02, 2.813e-02, -5.751e-03, 0.0, 0.0),
    4: (0.0, -1.488e-01, 2.31e-01, -1.691e-01, 3.8e-02, 1.079e-03, 0.0, 0.0),
    5: (0.0, -1.11e-01, 1.666e-01, -1.115e-01, 2.672e-02, 3.291e-03, 0.0, 0.0),
    6: (0.0, -5.385e-02, 1.12e-02, -2.6e-03, 1.08e-03, 9.289e-04, 0.0, 0.0),
    7: (0.0, -3.392e-02, -3.502e-02, 3.196e-02, -1.542e-02, 3.435e-03, 0.0, 0.0),
    8: (0.0, 4.702e-02, -4.147e-02, 1.321e-02, -2.995e-03, 3.092e-04, 0.0, 0.0),
    9: (-3.674, 7.337e-02, -4.872e-02, 1.523e-02, -2.177e-03, 1.177e-04, -4.407e-07, 0.0),
    10: (0.0, -5.134e-02, -1.838e-02, 1.603e-02, -3.9e-03, 4.635e-04, -2.775e-05, 6.702e-07),
    11: (-6.142, -5.661e-02, 1.58e-02, -3.294e-03, 4.797e-04, -4.867e-05, 2.993e-06, -7.898e-08),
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
