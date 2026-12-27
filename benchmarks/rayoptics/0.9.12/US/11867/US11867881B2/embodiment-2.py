"""US11867881B2/embodiment-2: miniature camera lens, 9 elements, 7.771 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.771 / 2
HALF_FIELD = 41.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.602, None),  # 1: stop
    (3.015, 0.39, (1.5444, 55.82)),
    (3.451, 0.362, None),
    (6.315, 0.331, (1.6449, 22.54)),
    (6.325, 0.076, None),  # 5
    (6.792, 0.382, (1.5444, 55.82)),
    (7.571, 0.105, None),
    (6.11, 0.8, (1.5444, 55.82)),
    (-12.934, 0.1, None),
    (19.104, 0.272, (1.6359, 23.82)),  # 10
    (7.41, 0.774, None),
    (69.119, 0.291, (1.6153, 25.94)),
    (56.644, 0.427, None),
    (13.096, 0.603, (1.661, 20.53)),
    (4.886, 0.394, None),  # 15
    (3.39, 1.332, (1.5661, 37.71)),
    (34.389, 1.515, None),
    (-4.887, 0.885, (1.5661, 37.71)),
    (11.634, 0.339, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.79031, 1.1145e-03, 7.5579e-04, -1.1436e-03, 1.2376e-03, -7.9255e-04, 2.9318e-04, -6.2981e-05, 7.3644e-06, -3.7909e-07),
    3: (-0.59264, -1.5899e-03, -2.7979e-03, 3.2344e-03, -2.728e-03, 1.6502e-03, -6.5395e-04, 1.5454e-04, -1.9163e-05, 9.4408e-07),
    4: (7.4138, -9.1169e-03, -1.2096e-02, 1.042e-02, -5.3177e-03, 1.6894e-03, -2.8425e-04, 3.3603e-06, 6.8412e-06, -7.6619e-07),
    5: (-9.0431, 3.2083e-02, -6.7565e-02, 6.761e-02, -4.0649e-02, 1.5808e-02, -4.0322e-03, 6.5839e-04, -6.3295e-05, 2.8096e-06),
    6: (9.8526, 3.0502e-02, -6.712e-02, 6.3388e-02, -3.5744e-02, 1.2187e-02, -2.4614e-03, 2.5849e-04, -7.9617e-06, -4.4042e-07),
    7: (-30.572, -4.6514e-03, -4.6916e-04, 9.9873e-06, -5.587e-06, -2.2408e-06, -3.5011e-07, -2.2425e-08, -4.4525e-09, -4.1538e-09),
    8: (-16.513, -2.8907e-03, -2.5935e-04, -5.402e-05, 5.3468e-06, 3.3141e-06, 7.4212e-07, 1.0954e-07, 5.0995e-09, -4.4554e-09),
    9: (9.3243, -8.9722e-03, -1.2683e-03, 2.0113e-03, -1.2199e-03, 4.8399e-04, -1.3242e-04, 2.4814e-05, -2.7362e-06, 1.3664e-07),
    10: (14.376, -3.1166e-03, -2.6932e-03, 3.4771e-03, -1.7057e-03, 4.5635e-04, -5.8735e-05, 4.7784e-07, 7.2699e-07, -6.0292e-08),
    11: (7.4125, 1.6785e-03, -2.764e-03, 2.1188e-03, -8.525e-04, 1.3561e-04, 1.3658e-05, -8.9063e-06, 1.3112e-06, -6.9157e-08),
    12: (717.56, 1.0192e-02, -1.6806e-02, 5.5966e-03, -1.89e-05, -7.3954e-04, 2.9795e-04, -5.7838e-05, 5.7936e-06, -2.379e-07),
    13: (324.15, 1.9754e-02, -2.1721e-02, 7.7779e-03, -1.3168e-03, -8.3403e-05, 8.656e-05, -1.7482e-05, 1.6197e-06, -5.8235e-08),
    14: (-613.19, 7.4599e-03, -3.8937e-03, 7.435e-04, -1.1554e-04, 1.7064e-05, -3.4207e-06, 5.0542e-07, -3.8465e-08, 1.1665e-09),
    15: (-57.066, -1.295e-02, 4.9739e-03, -1.9158e-03, 4.8701e-04, -8.2679e-05, 9.0325e-06, -6.0437e-07, 2.2468e-08, -3.5037e-10),
    16: (-13.841, -2.7956e-03, 1.1692e-04, -1.4644e-04, 2.3652e-05, -2.6629e-06, 2.0109e-07, -7.8518e-09, 9.5802e-11, 1.5128e-12),
    17: (-480.56, -3.8154e-04, -3.2545e-05, -4.623e-05, 4.6548e-06, -7.488e-08, -9.1913e-09, 4.9746e-10, -8.9178e-12, 5.0947e-14),
    18: (-0.5929, -1.0841e-02, 1.3879e-03, -9.8275e-05, 9.3594e-06, -7.5764e-07, 3.677e-08, -1.0113e-09, 1.4848e-11, -9.2413e-14),
    19: (2.5585, -7.2513e-03, 2.6194e-04, 1.1813e-05, -2.1389e-06, 1.2866e-07, -4.466e-09, 9.2634e-11, -1.0449e-12, 4.781e-15),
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
