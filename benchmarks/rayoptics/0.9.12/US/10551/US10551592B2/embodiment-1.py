"""US10551592B2/embodiment-1: miniature camera lens, 6 elements, 4.342 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.342 / 2.2
HALF_FIELD = 41.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (1.992, 0.49, (1.5891, 61.25)),
    (32.214, 0.04, None),
    (5.556, 0.23, (1.6613, 20.37)),
    (3.054, 0.354, None),  # 5
    (-5.057, 0.23, (1.8929, 20.36)),
    (-7.29, 0.229, None),
    (45.363, 0.519, (1.5352, 56.09)),
    (-24.514, 0.593, None),
    (13.346, 0.634, (1.5352, 56.09)),  # 10
    (-2.272, 0.78, None),
    (-1.629, 0.31, (1.5352, 56.09)),
    (7.163, 0.133, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.3054e-03, 6.0072e-03, -2.1927e-02, 7.957e-03, 6.4963e-03, -4.9998e-03, 0.0),
    3: (0.0, 2.7112e-02, -3.1849e-02, 7.7046e-03, 9.3813e-03, 7.6124e-03, -3.6599e-03, -3.4263e-03),
    4: (8.2658, -3.6615e-03, -2.1761e-02, 1.9632e-02, 1.5897e-02, 3.2361e-04, -3.1575e-03, -1.813e-03),
    5: (0.0, -4.982e-02, -6.6585e-03, -5.3567e-03, 1.2185e-03, 6.852e-03, 4.9986e-03, -4.0611e-03),
    6: (15.375, -1.7451e-02, 4.67e-02, -1.4058e-02, 1.3724e-03, 1.287e-03, -1.0348e-04, 1.8579e-03),
    7: (32.078, -1.1581e-04, 6.6046e-02, 1.7664e-02, -1.4806e-02, 3.7118e-03, -3.3321e-03, 2.08e-03),
    8: (0.0, -8.3534e-02, 3.7981e-02, -1.4002e-03, -5.4953e-04, 3.3357e-04, -5.4972e-04, 1.9828e-04),
    9: (0.0, -8.3608e-02, 7.831e-03, -4.101e-03, 2.3471e-03, -7.2783e-04, 3.891e-05, 1.2738e-04),
    10: (-84.201, -1.8277e-02, 2.2438e-03, -2.7986e-03, 3.177e-04, 4.6761e-07, 1.8541e-06, 5.9435e-07),
    11: (-0.26806, 3.147e-02, 2.9079e-03, -1.98e-03, 2.701e-04, 3.6912e-06, 3.089e-07, -3.8816e-07),
    12: (-3.2743, -4.2496e-02, 7.1289e-03, 1.5299e-04, -5.8596e-05, -5.5472e-06, 1.1725e-06, -7.0237e-08),
    13: (4.1711, -2.8928e-02, 3.1243e-03, -2.4361e-04, 6.2177e-06, -4.6391e-06, 7.9256e-07, -4.0169e-08),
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
