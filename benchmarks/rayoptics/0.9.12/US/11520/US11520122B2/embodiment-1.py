"""US11520122B2/embodiment-1: miniature camera lens, 8 elements, 7.762 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.762 / 2
HALF_FIELD = 41.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.571, None),  # 1: stop
    (3.145, 0.443, (1.5444, 55.82)),
    (3.789, 0.41, None),
    (6.889, 0.48, (1.6449, 22.54)),
    (6.239, 0.076, None),  # 5
    (6.857, 1.009, (1.5444, 55.82)),
    (-9.726, 0.099, None),
    (15.591, 0.309, (1.6359, 23.82)),
    (7.503, 0.821, None),
    (37.197, 0.267, (1.6153, 25.94)),  # 10
    (24.313, 0.414, None),
    (7.249, 0.48, (1.661, 20.53)),
    (3.938, 0.431, None),
    (3.424, 1.31, (1.5661, 37.71)),
    (25.82, 1.6, None),  # 15
    (-4.988, 0.858, (1.5661, 37.71)),
    (11.766, 0.327, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.229, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.96782, 6.43e-04, 7.9013e-04, -1.1265e-03, 1.241e-03, -7.9483e-04, 2.931e-04, -6.2802e-05, 7.4101e-06, -3.9112e-07),
    3: (-0.87528, -2.2659e-03, -3.0102e-03, 3.2699e-03, -2.7233e-03, 1.6561e-03, -6.5286e-04, 1.5439e-04, -1.9282e-05, 9.2823e-07),
    4: (8.2861, -8.966e-03, -1.2107e-02, 1.04e-02, -5.3095e-03, 1.6924e-03, -2.8298e-04, 3.1509e-06, 6.7523e-06, -7.736e-07),
    5: (-11.047, 3.2153e-02, -6.7457e-02, 6.7608e-02, -4.0655e-02, 1.5807e-02, -4.0324e-03, 6.5858e-04, -6.3356e-05, 2.7817e-06),
    6: (9.6593, 3.0659e-02, -6.7004e-02, 6.3446e-02, -3.5734e-02, 1.2187e-02, -2.4617e-03, 2.5839e-04, -7.9509e-06, -4.651e-07),
    7: (5.6841, -8.0189e-03, -1.0762e-03, 2.001e-03, -1.2348e-03, 4.7995e-04, -1.3317e-04, 2.4708e-05, -2.7495e-06, 1.3408e-07),
    8: (20.227, -3.0644e-03, -2.3698e-03, 3.4906e-03, -1.7098e-03, 4.5531e-04, -5.8887e-05, 4.5882e-07, 7.2948e-07, -5.8198e-08),
    9: (7.9403, 1.6117e-03, -2.7679e-03, 2.1328e-03, -8.502e-04, 1.3559e-04, 1.363e-05, -8.9153e-06, 1.311e-06, -6.8925e-08),
    10: (231.15, 1.0639e-02, -1.6873e-02, 5.597e-03, -1.8251e-05, -7.4031e-04, 2.977e-04, -5.7876e-05, 5.7924e-06, -2.3683e-07),
    11: (74.482, 1.8959e-02, -2.1516e-02, 7.783e-03, -1.3191e-03, -8.3756e-05, 8.6534e-05, -1.7485e-05, 1.6189e-06, -5.8357e-08),
    12: (-136.8, 9.2011e-03, -3.8798e-03, 7.5715e-04, -1.1485e-04, 1.7072e-05, -3.4217e-06, 5.0482e-07, -3.8533e-08, 1.1539e-09),
    13: (-34.748, -1.1597e-02, 4.9981e-03, -1.9221e-03, 4.8673e-04, -8.2672e-05, 9.0332e-06, -6.0435e-07, 2.2459e-08, -3.5216e-10),
    14: (-12.105, -2.656e-03, 1.0847e-04, -1.5107e-04, 2.3474e-05, -2.6612e-06, 2.0155e-07, -7.8116e-09, 9.78e-11, 1.593e-12),
    15: (-5.9029, -4.4759e-04, -1.008e-04, -4.4003e-05, 4.6643e-06, -7.5524e-08, -9.2152e-09, 4.966e-10, -8.9172e-12, 5.5187e-14),
    16: (-0.53842, -1.1078e-02, 1.3878e-03, -9.8134e-05, 9.3648e-06, -7.5755e-07, 3.6774e-08, -1.0114e-09, 1.4844e-11, -9.2607e-14),
    17: (2.6637, -7.5602e-03, 2.6326e-04, 1.2089e-05, -2.1422e-06, 1.286e-07, -4.465e-09, 9.269e-11, -1.0442e-12, 4.7329e-15),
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
