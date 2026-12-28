"""US11460675B2/example-1: miniature camera lens, 8 elements, 7.79 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.79 / 2.3
HALF_FIELD = 36.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.657, None),  # 1: stop
    (2.525, 0.722, (1.5445, 56.4)),
    (7.235, 0.053, None),
    (3.637, 0.249, (1.6707, 19.2)),
    (2.696, 0.166, None),  # 5
    (7.756, 0.649, (1.5445, 56.4)),
    (15.075, 0.401, None),
    (34.51, 0.368, (1.5445, 56.4)),
    (92.127, 1.153, None),
    (-4.201, 0.39, (1.6707, 19.2)),  # 10
    (-4.104, 0.01, None),
    (-6.28, 0.476, (1.5348, 55.7)),
    (-94.242, 0.114, None),
    (3.147, 0.432, (1.5348, 55.7)),
    (3.979, 0.496, None),  # 15
    (2.554, 0.692, (1.5348, 55.7)),
    (2.058, 0.4, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 1.458, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.6427, 3.47e-03, 5.278e-03, -4.777e-05, -6.501e-03, 8.264e-03, -4.945e-03, 1.615e-03, -2.744e-04, 1.848e-05),
    3: (0.0, -2.198e-02, 4.677e-02, -3.543e-02, 8.898e-03, 8.257e-03, -8.52e-03, 3.503e-03, -7.274e-04, 6.203e-05),
    4: (-1.244, -4.584e-02, 5.237e-02, -4.23e-02, 1.407e-02, 6.559e-03, -8.389e-03, 3.5e-03, -7.015e-04, 5.736e-05),
    5: (-2.929, -5.263e-03, 1.572e-02, -3.369e-02, 5.846e-02, -6.357e-02, 4.277e-02, -1.698e-02, 3.635e-03, -3.197e-04),
    6: (0.0, 2.007e-02, -1.691e-02, 3.026e-02, -2.197e-02, 3.313e-03, 6.611e-03, -4.783e-03, 1.317e-03, -1.333e-04),
    7: (0.0, -9.613e-03, 2.763e-02, -5.736e-02, 7.226e-02, -5.14e-02, 1.908e-02, -2.166e-03, -6.619e-04, 1.666e-04),
    8: (0.0, -4.623e-02, 1.852e-03, -1.178e-02, 1.435e-02, -9.408e-03, 1.189e-03, 2.114e-03, -1.168e-03, 1.897e-04),
    9: (0.0, -4.072e-02, 9.772e-03, -8.858e-03, -6.631e-03, 1.91e-02, -1.664e-02, 7.49e-03, -1.749e-03, 1.69e-04),
    10: (0.0, -8.503e-02, 4.128e-02, -1.838e-02, -1.121e-03, 6.95e-03, -4.01e-03, 1.009e-03, -1.015e-04, 7.992e-07),
    11: (0.0, -7.198e-02, 4.719e-02, -2.654e-02, 4.915e-03, 3.377e-03, -2.488e-03, 6.953e-04, -9.305e-05, 4.947e-06),
    12: (0.0, 4.102e-02, -6.959e-04, -1.361e-02, 8.036e-03, -2.654e-03, 5.705e-04, -8.147e-05, 6.843e-06, -2.416e-07),
    13: (0.0, -7.224e-03, 1.635e-02, -9.934e-03, 2.415e-03, -2.295e-04, -1.646e-05, 6.112e-06, -5.523e-07, 1.771e-08),
    14: (-1.109, -2.9e-02, 1.039e-02, -6.615e-03, 2.216e-03, -4.587e-04, 5.899e-05, -4.487e-06, 1.837e-07, -3.118e-09),
    15: (0.0, -5.256e-03, -2.2e-03, -1.527e-03, 7.353e-04, -1.544e-04, 1.814e-05, -1.209e-06, 4.266e-08, -6.204e-10),
    16: (-1.275, -1.006e-01, 3.089e-02, -7.606e-03, 1.256e-03, -1.31e-04, 8.551e-06, -3.398e-07, 7.548e-09, -7.217e-11),
    17: (-4.853, -4.815e-02, 1.257e-02, -2.652e-03, 3.708e-04, -3.273e-05, 1.819e-06, -6.213e-08, 1.195e-09, -9.91e-12),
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
