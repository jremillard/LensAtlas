"""US10871631B2/embodiment-1: miniature camera lens, 6 elements, 4.111 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.111 / 2.2
HALF_FIELD = 43.265

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.129, 0.419, (1.5449, 55.93)),
    (11.268, 0.04, None),
    (4.333, 0.25, (1.8081, 22.76)),
    (3.402, 0.364, None),  # 5
    (-3.895, 0.23, (1.6713, 19.24)),
    (-11.893, 0.08, None),
    (6.059, 0.536, (1.5352, 56.09)),
    (-13.578, 0.673, None),
    (10.502, 0.617, (1.5352, 56.09)),  # 10
    (-2.222, 0.845, None),
    (-1.555, 0.31, (1.5352, 56.09)),
    (6.759, 0.14, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.073832, 1.2274e-02, 1.1572e-02, -1.0242e-02, 1.6575e-02, -4.4044e-03, -9.585e-04, 3.3082e-03),
    3: (-23.448, 1.117e-02, -4.4494e-03, 1.9078e-02, 5.6079e-03, -3.5793e-03, 2.9435e-03, 2.605e-03),
    4: (-13.485, -2.5821e-02, -1.4102e-02, 1.4462e-02, 1.2946e-02, 1.8982e-03, -3.0259e-03, -3.3293e-03),
    5: (-0.98113, -6.4386e-02, -1.1561e-02, -4.0748e-03, 1.868e-03, 7.6899e-03, 5.4177e-03, -8.034e-03),
    6: (10.137, -2.2102e-02, -4.3033e-03, -2.2866e-02, 3.0368e-03, 6.2484e-05, -1.9412e-03, 8.3264e-03),
    7: (63.913, -3.5508e-02, 4.392e-02, 1.7417e-02, -1.9015e-02, 1.3759e-03, -3.2372e-03, 2.6283e-03),
    8: (-0.73491, -9.9414e-02, 5.2679e-02, -2.4654e-03, -2.7521e-03, -1.4965e-04, -2.0252e-04, 2.9572e-04),
    9: (30.259, -7.224e-02, -5.6976e-03, -1.487e-03, 3.4023e-03, -3.989e-04, 1.6082e-04, 2.7792e-04),
    10: (15.569, -2.3442e-02, 2.8511e-03, -3.46e-03, 2.1598e-04, 5.696e-06, 6.1203e-06, 2.7794e-07),
    11: (-0.33982, 3.2375e-02, 4.9336e-03, -1.952e-03, 2.7133e-04, -1.528e-06, -3.0762e-07, -2.4303e-07),
    12: (-2.866, -4.1013e-02, 8.1671e-03, 1.7178e-04, -6.4471e-05, -6.7262e-06, 1.1991e-06, -4.5523e-08),
    13: (3.6044, -2.8342e-02, 3.0158e-03, -2.7046e-04, 6.7015e-06, -4.3335e-06, 8.2665e-07, -4.5378e-08),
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
