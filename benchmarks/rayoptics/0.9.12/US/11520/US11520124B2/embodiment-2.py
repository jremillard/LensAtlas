"""US11520124B2/embodiment-2: miniature camera lens, 7 elements, 6.69 mm, f/1.57. RayOptics 0.9.12.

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
EPD = 6.69 / 1.57
HALF_FIELD = 41.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.984, None),  # 1: stop
    (2.692, 1.314, (1.497, 81.5)),
    (9.281, 0.334, None),
    (8.72, 0.256, (1.67, 19.39)),
    (6.222, 0.482, None),  # 5
    (-55.861, 0.477, (1.545, 55.81)),
    (-18.225, 0.098, None),
    (7.612, 0.3, (1.6153, 25.94)),
    (6.097, 0.553, None),
    (-76.628, 0.401, (1.5661, 37.71)),  # 10
    (-67.007, 0.346, None),
    (3.717, 0.756, (1.545, 55.81)),
    (29.363, 1.172, None),
    (-2.829, 0.508, (1.545, 55.81)),
    (15.231, 0.35, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.293, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.3239, 1.3558e-03, 6.2223e-04, 1.6869e-04, -5.2174e-04, 4.2472e-04, -1.7559e-04, 4.0069e-05, -4.8136e-06, 2.3326e-07),
    3: (-10.818, -3.8402e-03, 5.2856e-04, 2.7165e-04, -1.1277e-03, 1.0986e-03, -5.4524e-04, 1.4897e-04, -2.1338e-05, 1.2517e-06),
    4: (17.774, -2.2075e-02, -3.7535e-03, 1.3315e-02, -1.4695e-02, 1.0403e-02, -4.6108e-03, 1.2351e-03, -1.8263e-04, 1.1438e-05),
    5: (-10.0, -9.0522e-03, 4.4031e-03, -8.8399e-03, 1.8149e-02, -1.7924e-02, 1.0152e-02, -3.3092e-03, 5.7574e-04, -4.0976e-05),
    6: (-85.0, 6.2582e-03, -1.3628e-02, 1.749e-02, -2.4151e-02, 2.0184e-02, -1.0301e-02, 3.1201e-03, -5.1468e-04, 3.5737e-05),
    7: (-10.0, -9.2594e-03, -1.5821e-03, 1.0084e-02, -1.5759e-02, 1.0723e-02, -4.133e-03, 8.8807e-04, -9.0523e-05, 2.5722e-06),
    8: (-0.046024, -6.234e-02, 7.9093e-03, 1.0265e-02, -1.6467e-02, 1.137e-02, -4.5896e-03, 1.0789e-03, -1.3147e-04, 6.0201e-06),
    9: (-11.419, -4.0725e-02, -1.5718e-03, 1.1755e-02, -1.2122e-02, 6.8299e-03, -2.3629e-03, 5.0069e-04, -5.9651e-05, 3.0547e-06),
    10: (-6.288, -7.2748e-03, 1.6897e-03, 1.4384e-03, -1.77e-03, 7.3444e-04, -1.9802e-04, 3.6407e-05, -3.9869e-06, 1.8807e-07),
    11: (2.8164, -4.4698e-02, 1.5174e-02, -4.2529e-03, 1.5542e-03, -6.2002e-04, 1.5225e-04, -2.0202e-05, 1.3592e-06, -3.6651e-08),
    12: (-11.8, -4.0591e-04, -7.1325e-03, 1.7758e-03, -2.5907e-04, -7.2833e-07, 5.8706e-06, -7.6014e-07, 3.965e-08, -7.6647e-10),
    13: (-5.2588, 1.9679e-02, -1.0663e-02, 1.7664e-03, -9.8471e-05, -2.5398e-05, 6.2306e-06, -5.8278e-07, 2.5757e-08, -4.4478e-10),
    14: (-0.76947, -1.8073e-03, 7.6939e-04, -5.9419e-04, 1.7252e-04, -2.211e-05, 1.539e-06, -6.1142e-08, 1.3122e-09, -1.1864e-11),
    15: (-4.5025, -1.906e-02, 4.5212e-03, -1.059e-03, 1.6032e-04, -1.4751e-05, 8.2764e-07, -2.796e-08, 5.2817e-10, -4.3213e-12),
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
