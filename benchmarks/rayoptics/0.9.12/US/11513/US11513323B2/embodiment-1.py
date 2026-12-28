"""US11513323B2/embodiment-1: wide-angle lens, 8 elements, 7.83 mm, f/1.95. RayOptics 0.9.12.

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
EPD = 7.83 / 1.95
HALF_FIELD = 45.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.539, None),  # 1: stop
    (3.472, 0.698, (1.545, 55.81)),
    (4.338, 0.329, None),
    (8.008, 0.231, (1.6701, 19.39)),
    (7.237, 0.032, None),  # 5
    (7.688, 0.834, (1.545, 55.81)),
    (-11.99, 0.078, None),
    (14.835, 0.26, (1.6701, 19.39)),
    (8.965, 0.895, None),
    (30.897, 0.27, (1.661, 20.53)),  # 10
    (28.396, 0.703, None),
    (11.884, 0.719, (1.661, 20.53)),
    (4.416, 0.318, None),
    (2.923, 1.011, (1.5661, 37.71)),
    (13.596, 1.784, None),  # 15
    (-4.32, 0.661, (1.545, 55.81)),
    (25.797, 0.375, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.231, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.7789, 5.6332e-04, -1.914e-05, -9.1365e-04, 9.2793e-04, -5.5589e-04, 1.9707e-04, -4.1994e-05, 4.998e-06, -2.5783e-07),
    3: (-0.19649, -1.2668e-04, -4.4738e-03, 4.2215e-03, -3.6863e-03, 2.1151e-03, -7.7783e-04, 1.7105e-04, -1.9182e-05, 7.6386e-07),
    4: (12.067, -7.5221e-03, -1.5439e-02, 1.241e-02, -6.3677e-03, 2.2241e-03, -5.4688e-04, 9.853e-05, -1.1472e-05, 5.7613e-07),
    5: (-20.388, 2.5315e-02, -5.5168e-02, 4.6322e-02, -2.0164e-02, 3.8426e-03, 2.317e-04, -2.379e-04, 3.8591e-05, -2.0755e-06),
    6: (12.544, 2.1138e-02, -4.9156e-02, 3.9828e-02, -1.5026e-02, 6.4077e-04, 1.5406e-03, -5.7503e-04, 8.8437e-05, -5.2848e-06),
    7: (5.3688, -4.133e-03, -6.0271e-03, 5.5285e-03, -2.3802e-03, 3.5322e-04, 9.3667e-05, -4.9551e-05, 8.3665e-06, -5.3368e-07),
    8: (39.522, 8.0458e-03, -9.3433e-03, 6.6533e-03, -2.4568e-03, 2.2046e-04, 1.665e-04, -6.5269e-05, 9.5236e-06, -5.1899e-07),
    9: (8.8354, 8.1632e-03, -3.9717e-03, 6.2513e-04, 1.0813e-03, -1.0015e-03, 4.0629e-04, -8.8279e-05, 9.9768e-06, -4.6454e-07),
    10: (99.0, -1.6777e-03, -9.7471e-03, 2.9889e-03, 6.5085e-04, -1.04e-03, 4.3952e-04, -9.6643e-05, 1.1136e-05, -5.2983e-07),
    11: (6.0167, 2.0741e-03, -1.3135e-02, 5.9473e-03, -1.6032e-03, 1.653e-04, 2.9888e-05, -1.1938e-05, 1.4605e-06, -6.2331e-08),
    12: (-99.0, -1.7023e-03, 6.4355e-04, -4.6248e-04, -7.1455e-07, 4.6604e-05, -1.5409e-05, 2.3213e-06, -1.7381e-07, 5.2391e-09),
    13: (-29.896, -1.2659e-02, 4.6155e-03, -1.5099e-03, 3.2676e-04, -4.7692e-05, 4.4884e-06, -2.5931e-07, 8.3507e-09, -1.1422e-10),
    14: (-10.771, 1.8213e-03, -2.1095e-03, 5.9537e-04, -1.5474e-04, 2.5473e-05, -2.5226e-06, 1.4638e-07, -4.5657e-09, 5.8889e-11),
    15: (5.939, -1.2744e-03, -9.0099e-05, -1.3318e-04, 2.0109e-05, -1.2847e-06, 4.2043e-08, -6.3775e-10, 1.6463e-12, 3.5136e-14),
    16: (-0.68046, -8.8309e-03, 1.026e-03, -6.1375e-05, 5.7605e-06, -4.6779e-07, 2.2217e-08, -5.921e-10, 8.314e-12, -4.8062e-14),
    17: (12.492, -4.62e-03, -6.2122e-05, 2.5789e-05, -9.6684e-07, -2.8951e-08, 3.0567e-09, -9.0427e-11, 1.2103e-12, -6.2625e-15),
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
