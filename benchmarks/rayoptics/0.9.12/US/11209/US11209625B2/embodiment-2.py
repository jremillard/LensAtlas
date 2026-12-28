"""US11209625B2/embodiment-2: miniature camera lens, 6 elements, 3.247 mm, f/2.05. RayOptics
0.9.12.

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
EPD = 3.247 / 2.05
HALF_FIELD = 44.825

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (2.146, 0.381, (1.5445, 55.99)),
    (26.202, 0.134, None),
    (-25.834, 0.287, (1.5445, 55.99)),
    (-29.608, 0.064, None),  # 5
    (10.419, 0.22, (1.6613, 20.37)),
    (6.359, 0.293, None),
    (-4.006, 0.396, (1.5352, 56.09)),
    (-1.938, 0.264, None),
    (-0.784, 0.241, (1.6713, 19.24)),  # 10
    (-1.094, 0.06, None),
    (1.01, 0.804, (1.5352, 56.09)),
    (0.992, 1.071, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.4014, -6.0118e-02, -8.2004e-02, 3.1487e-01, -5.441e-01, -5.2244e-01, 2.2201e+00, -1.6458e+00),
    3: (63.011, -5.0591e-02, 5.9758e-02, -4.8023e-02, -1.0614e-01, -2.2379e-01, 1.3376e+00, -1.5473e+00),
    4: (1025.6, 1.5343e-02, 3.0352e-02, 5.7202e-02, -3.0238e-01, -6.4908e-01, 2.5168e+00, -2.7189e+00),
    5: (-93.543, -6.2826e-02, -6.9158e-02, -6.4567e-02, 1.0352e-02, -1.9254e-01, 3.0218e-01, -2.8505e-01),
    6: (115.21, -1.52e-01, -1.2965e-01, -7.4801e-02, 1.7854e-01, 1.7115e-01, -4.9751e-02, -9.3149e-02),
    7: (1.7788, -5.4813e-02, -9.3005e-02, -3.9759e-03, 7.7768e-02, 3.5394e-02, -4.6e-02, 2.6278e-02),
    8: (-4.4913, -1.1625e-01, 2.9037e-02, 6.917e-03, -4.6258e-02, -2.8124e-02, 7.7416e-02, -1.1566e-02),
    9: (1.5066, -1.0771e-01, 5.527e-02, 2.3224e-02, 7.6645e-03, 1.2913e-02, 7.0776e-03, -2.3475e-03),
    10: (-5.804, -1.1168e-02, 1.5783e-03, 9.7164e-03, -8.5334e-04, -4.9124e-03, -1.9964e-03, 1.1713e-03),
    11: (-4.0124, 5.1526e-02, -1.3914e-02, -1.2566e-03, 3.0259e-04, 2.2569e-04, 2.8569e-05, -2.2168e-05),
    12: (-7.2114, -6.9139e-02, 1.0837e-02, 8.3491e-05, -4.9531e-05, -5.1273e-06, -2.0676e-06, 3.3958e-07),
    13: (-4.4817, -3.9168e-02, 7.2404e-03, -9.4019e-04, 5.2863e-05, -5.1177e-07, -5.4626e-08, 1.2878e-09),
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
