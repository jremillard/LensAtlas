"""US11215799B2/embodiment-2: miniature camera lens, 6 elements, 3.844 mm, f/2.03. RayOptics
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
EPD = 3.844 / 2.03
HALF_FIELD = 39.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (1.792, 0.24, (1.5449, 55.93)),
    (2.041, 0.09, None),
    (2.857, 0.617, (1.5449, 55.93)),
    (-4.599, 0.062, None),  # 5
    (3.875, 0.22, (1.6713, 19.24)),
    (1.894, 0.536, None),
    (16.785, 0.322, (1.651, 21.51)),
    (6.728, 0.338, None),
    (7.849, 0.646, (1.5449, 55.93)),  # 10
    (-1.221, 0.252, None),
    (-2.697, 0.52, (1.5449, 55.93)),
    (1.627, 0.739, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7366, -9.0745e-03, -4.4272e-02, -7.4458e-03, -1.7895e-02, -1.4228e-02, 2.7182e-02, -4.9722e-03),
    3: (-1.8135, -1.6547e-02, -3.3146e-02, -3.958e-02, -4.678e-03, 1.5597e-02, 1.0242e-02, -4.3566e-03),
    4: (-0.2431, 4.4275e-03, 7.2836e-03, -7.2347e-03, 4.0523e-03, 7.0169e-03, 2.5269e-03, -5.0542e-03),
    5: (-62.39, -4.8118e-02, -1.0525e-03, 2.0623e-02, -6.8855e-04, -1.74e-03, -3.6579e-03, -5.5376e-04),
    6: (0.0, -6.0451e-02, -4.9066e-03, 5.4148e-03, 1.3701e-03, 2.3269e-03, 3.881e-03, -4.8043e-03),
    7: (-7.3274, 3.2857e-02, -3.5772e-03, -1.27e-02, 1.2168e-02, 1.0273e-02, -1.1015e-02, 3.9027e-03),
    8: (0.0, -1.4115e-01, 5.0859e-02, 6.3652e-03, -1.9418e-02, -1.6228e-04, 9.301e-03, -4.475e-03),
    9: (0.0, -1.8835e-01, 6.3117e-02, -1.4994e-02, -2.7015e-04, 1.8448e-03, 3.7633e-04, -3.1405e-04),
    10: (0.0, -8.0273e-02, 2.239e-04, 3.6758e-03, 1.3569e-04, 8.1715e-07, 2.197e-05, -1.4487e-05),
    11: (-3.9925, -2.9245e-02, 1.6292e-02, -2.9953e-04, -2.4861e-04, -4.0228e-05, -1.1097e-06, 1.3592e-06),
    12: (0.0, 9.3183e-03, 3.9399e-03, 1.6136e-04, -2.5283e-05, -7.3271e-06, -8.8864e-07, 2.5256e-07),
    13: (-10.279, -2.7357e-02, 4.4634e-03, -5.5966e-04, 1.9915e-05, 1.3591e-06, -1.5205e-07, 6.2546e-09),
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
