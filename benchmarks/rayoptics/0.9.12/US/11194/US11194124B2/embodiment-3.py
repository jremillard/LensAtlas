"""US11194124B2/embodiment-3: miniature camera lens, 7 elements, 6.101 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 6.101 / 1.9
HALF_FIELD = 32.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.226, None),  # 1: stop
    (2.951, 0.597, (1.5439, 55.95)),
    (4.264, 0.321, None),
    (4.445, 0.663, (1.5439, 55.95)),
    (-8.94, 0.055, None),  # 5
    (-7.169, 0.552, (1.6713, 19.24)),
    (-15.267, 0.719, None),
    (-2.988, 0.329, (2.154, 17.15)),
    (-4.204, 0.065, None),
    (3.731, 0.746, (1.6713, 19.24)),  # 10
    (7.187, 0.732, None),
    (5.365, 0.729, (2.154, 17.15)),
    (3.305, 0.608, None),
    (4.562, 0.623, (1.5439, 55.95)),
    (3.731, 0.11, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.625, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.4691e-02, -2.8746e-03, -8.1159e-04, -3.5574e-04, 2.5191e-04, -3.9154e-05, 1.8582e-06),
    3: (0.0, -3.0479e-02, -5.6473e-03, 1.2845e-03, 9.8157e-06, 3.62e-04, -1.3081e-04, 9.3132e-06),
    4: (0.0, -2.4984e-02, -4.5556e-03, 1.495e-03, 1.7893e-03, -3.9412e-04, -8.1998e-06, -8.9485e-06),
    5: (0.0, -1.8002e-02, -2.5642e-03, 1.0163e-03, 3.8454e-04, -5.3843e-05, 2.281e-05, -1.3701e-05),
    6: (0.0, 5.0819e-03, -3.3407e-03, -1.9867e-03, 6.4864e-05, 4.6914e-04, -4.794e-05, -8.2603e-06),
    7: (0.0, 6.2985e-03, -4.3496e-03, -2.0199e-03, 2.2442e-05, 4.0162e-04, -2.0368e-05, -1.5639e-05),
    8: (0.0, -1.3054e-02, 1.225e-02, -1.5207e-02, 1.1392e-02, -4.8389e-03, 1.0714e-03, -9.6761e-05),
    9: (0.0, -4.5852e-02, 1.5172e-02, -1.4507e-03, -1.0176e-03, 6.0331e-04, -1.7671e-04, 2.2073e-05),
    10: (0.0, -3.1082e-02, -1.5723e-02, 1.4573e-02, -6.9208e-03, 1.8927e-03, -3.2144e-04, 2.409e-05),
    11: (0.0, 5.3037e-02, -5.1707e-02, 2.4047e-02, -6.8728e-03, 1.1843e-03, -1.123e-04, 4.4852e-06),
    12: (-11.809, -2.9974e-02, 3.5556e-03, -3.1189e-04, -3.4441e-05, 1.7319e-05, -1.3064e-06, -1.7895e-08),
    13: (0.0, -6.8914e-02, 1.8403e-02, -5.1582e-03, 1.0875e-03, -1.4778e-04, 1.1082e-05, -3.4566e-07),
    14: (0.0, -6.6656e-02, 5.6721e-04, 1.9601e-03, -3.6863e-06, -7.3264e-05, 9.3176e-06, -3.525e-07),
    15: (0.0, -4.5783e-02, -9.4783e-04, 1.6661e-03, -2.7458e-04, 2.0366e-05, -7.2108e-07, 9.2721e-09),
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
