"""US11994747B2/example-3: miniature camera lens, 9 elements, 5.88 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.88 / 2
HALF_FIELD = 38.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.374, 0.817, (1.5443, 55.9)),  # 1: stop
    (20.346, 0.034, None),
    (4.679, 0.242, (1.6707, 19.2)),
    (3.113, 0.356, None),
    (509.089, 0.262, (1.6707, 19.2)),  # 5
    (39.827, 0.244, None),
    (22.485, 0.391, (1.5443, 55.9)),
    (-104.518, 0.054, None),
    (131.577, 0.299, (1.5443, 55.9)),
    (-93.282, 0.223, None),  # 10
    (-24.211, 0.676, (1.5443, 55.9)),
    (-81.259, 0.27, None),
    (-3.08, 0.255, (1.6707, 19.2)),
    (-2.73, 0.068, None),
    (4.807, 0.705, (1.5443, 55.9)),  # 15
    (12.538, 0.585, None),
    (-80.842, 0.481, (1.5443, 55.9)),
    (2.693, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.637, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2314, 1.734e-03, 1.107e-03, -2.207e-03, 2.233e-03, -1.285e-03, 3.962e-04, -5.287e-05),
    2: (0.0, -4.014e-02, 5.756e-02, -5.923e-02, 4.377e-02, -2.069e-02, 5.444e-03, -6.046e-04),
    3: (-8.896, -4.06e-02, 2.627e-02, -1.464e-02, 8.716e-03, -4.475e-03, 1.357e-03, -1.583e-04),
    4: (-8.968, 1.965e-02, -3.661e-02, 3.775e-02, -3.132e-02, 1.673e-02, -4.895e-03, 6.422e-04),
    5: (0.0, 1.815e-02, -7.427e-03, -3.723e-03, 2.93e-03, 5.495e-03, -3.959e-03, 6.654e-04),
    6: (0.0, 1.175e-02, -3.274e-03, 4.353e-03, -6.775e-03, 1.21e-02, -4.757e-03, 3.163e-04),
    7: (0.0, -5.019e-02, 3.05e-02, -5.065e-02, 3.736e-02, -1.655e-02, 6.524e-03, -1.455e-03),
    8: (0.0, -1.849e-02, -2.175e-02, -1.689e-02, 1.274e-02, 2.154e-04, -1.46e-03, 9.461e-05),
    9: (0.0, 4.206e-02, -7.631e-02, 2.362e-02, -1.327e-03, 3.673e-04, -5.538e-04, -4.085e-05),
    10: (0.0, 2.095e-02, -4.816e-02, 8.479e-03, 1.117e-03, 2e-04, -5.802e-04, 1.587e-04),
    11: (0.0, -3.297e-02, 4.47e-03, -1.375e-02, 1.746e-04, 1.36e-03, 3.856e-04, -1.395e-04),
    12: (0.0, -9.233e-02, 4.256e-02, -1.177e-02, -5.878e-04, 1.414e-03, -3.5e-04, 2.853e-05),
    13: (0.09966, -5.585e-02, 3.385e-02, -9.825e-03, 2.769e-03, -5.119e-04, 4.908e-05, -2.245e-06),
    14: (-2.828, -1.637e-02, 2.509e-03, -2.27e-03, 1.792e-03, -3.559e-04, 1.895e-05, 3.049e-07),
    15: (0.0, -8.773e-03, -1.242e-02, 3.731e-03, -7.358e-04, 5.821e-05, 5.047e-06, -7.753e-07),
    16: (0.0, 8.733e-03, -4.311e-03, 2.44e-04, 7.847e-05, -1.499e-05, 9.943e-07, -2.398e-08),
    17: (0.0, -6.431e-02, 1.744e-02, -1.969e-03, 8.485e-05, 1.575e-06, -2.449e-07, 5.554e-09),
    18: (-9.489, -3.812e-02, 9.942e-03, -1.856e-03, 2.171e-04, -1.523e-05, 5.898e-07, -9.629e-09),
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
