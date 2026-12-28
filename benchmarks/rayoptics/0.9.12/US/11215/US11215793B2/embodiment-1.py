"""US11215793B2/embodiment-1: wide-angle lens, 6 elements, 3.156 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.156 / 2.2
HALF_FIELD = 45.595

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.02, None),  # 1: stop
    (2.969, 0.22, (1.5445, 55.99)),
    (5.071, 0.035, None),
    (3.831, 0.359, (1.5445, 55.99)),
    (33.29, 0.142, None),  # 5
    (2.069, 0.23, (1.6613, 20.37)),
    (2.221, 0.352, None),
    (-4.335, 0.427, (1.5352, 56.09)),
    (-1.802, 0.19, None),
    (-0.774, 0.337, (1.6713, 19.24)),  # 10
    (-1.333, 0.032, None),
    (1.061, 0.938, (1.5352, 56.09)),
    (1.192, 0.926, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.2147, -9.6555e-02, 2.9915e-02, -2.1254e-01, -1.9129e-02, 2.7524e-01, 3.671e-01, -8.3048e-01),
    3: (-18.398, 5.7919e-02, -2.1461e-02, -6.2269e-01, -2.0864e-01, 7.0847e-01, 1.4427e+00, -2.3532e+00),
    4: (4.4927, 1.442e-01, -3.3576e-02, -5.2647e-01, -2.9835e-01, 6.0641e-01, 4.8585e-01, -1.6002e+00),
    5: (0.0, -1.5601e-01, 9.5393e-02, -2.6159e-01, 1.4346e-01, -1.6938e-01, -4.5196e-01, 5.2883e-01),
    6: (-5.1707, -1.1597e-01, -6.8702e-02, -1.0319e-01, 6.1844e-02, 1.3683e-01, 1.3636e-01, -1.4963e-01),
    7: (1.4572, -5.9278e-02, -1.3617e-01, -5.3618e-03, 1.1139e-01, 1.4578e-02, -5.7346e-02, 1.6603e-02),
    8: (0.0, -1.4793e-01, 8.4895e-02, 2.2494e-02, -3.0077e-02, -3.6114e-03, 1.0793e-01, -8.2553e-02),
    9: (1.4475, -1.1754e-01, 7.8233e-02, 2.9966e-02, 5.4429e-03, 1.231e-02, 9.5595e-03, 5.669e-03),
    10: (-5.4726, -1.9519e-02, -1.1834e-03, 9.0235e-03, -5.9842e-03, -7.0501e-03, -1.3675e-03, 1.7819e-03),
    11: (-4.7813, 4.7774e-02, -1.7699e-02, -1.0714e-03, 6.0697e-04, 2.9828e-04, 8.6982e-05, -3.6152e-05),
    12: (-7.0629, -7.4265e-02, 1.107e-02, 1.3182e-04, -4.4451e-05, -5.1093e-06, -1.9921e-06, 3.1643e-07),
    13: (-4.2714, -4.0628e-02, 7.1145e-03, -9.4871e-04, 5.2096e-05, -6.0457e-07, -8.629e-08, 7.9003e-09),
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
