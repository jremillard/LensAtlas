"""US11971525B2/embodiment-1: miniature camera lens, 8 elements, 6.139 mm, f/1.86. RayOptics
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
EPD = 6.139 / 1.86
HALF_FIELD = 23.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.842, None),  # 1: stop
    (1.852, 0.942, (1.5444, 55.82)),
    (33.899, 0.06, None),
    (45.835, 0.382, (1.5444, 55.82)),
    (-16.297, 0.052, None),  # 5
    (-138.728, 0.241, (1.6701, 19.39)),
    (2.391, 0.111, None),
    (1.741, 0.283, (1.64, 23.54)),
    (2.496, 0.215, None),
    (10.09, 0.24, (1.5444, 55.82)),  # 10
    (3.399, 0.452, None),
    (-239.579, 0.375, (1.6701, 19.39)),
    (-12.656, 0.59, None),
    (3.422, 0.24, (1.5444, 55.82)),
    (2.63, 0.46, None),  # 15
    (-18.897, 0.535, (1.5444, 55.82)),
    (12.49, 0.302, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.062697, -9.446e-03, 2.4453e-03, 2.3374e-03, -8.0042e-03, 7.0261e-03, -3.5533e-03, 1.097e-03, -2.0855e-04, 1.6274e-05),
    3: (397.21, 1.8622e-02, 2.8016e-03, -6.9051e-04, -4.3418e-04, -1.635e-04, -2.1986e-05, 1.7289e-05, 4.7623e-08, 8.8584e-08),
    4: (466.22, 2.5817e-02, 1.2349e-03, -3.3787e-04, -7.9502e-05, 1.2613e-04, 5.6955e-05, -1.0372e-05, -4.1243e-07, 4.5565e-07),
    5: (-647.62, -2.9752e-02, 3.4361e-02, -1.8931e-02, 1.1171e-02, -7.6361e-03, 5.2308e-03, -2.2503e-03, 5.0713e-04, -4.9398e-05),
    6: (1000.0, -1.7944e-02, 3.0631e-02, -1.2998e-02, 1.2962e-02, -1.8317e-02, 1.5292e-02, -7.1679e-03, 1.7991e-03, -1.879e-04),
    7: (1.1231, -1.1397e-01, 7.9562e-02, -5.0891e-02, 5.8097e-02, -8.7859e-02, 8.0566e-02, -4.5629e-02, 1.4357e-02, -1.8305e-03),
    8: (-0.28459, -1.5313e-01, 2.8289e-02, 1.5846e-02, 2.149e-03, -1.0395e-01, 1.3592e-01, -7.5889e-02, 2.0702e-02, -2.3292e-03),
    9: (-17.459, 3.069e-02, -3.2812e-02, -1.3397e-01, 7.6175e-01, -1.7208e+00, 2.3045e+00, -1.8402e+00, 8.2002e-01, -1.5658e-01),
    10: (-846.06, -9.8736e-02, 5.067e-02, 3.1494e-01, -7.5248e-01, 1.2086e+00, -1.383e+00, 1.0377e+00, -4.3297e-01, 7.3589e-02),
    11: (-50.07, -4.2466e-02, 1.7662e-01, -4.0352e-01, 1.168e+00, -2.4716e+00, 3.4184e+00, -2.8993e+00, 1.3611e+00, -2.6869e-01),
    12: (1000.0, -1.0418e-01, -5.8519e-02, 2.5322e-01, -6.7328e-01, 1.0506e+00, -1.0447e+00, 6.6128e-01, -2.5368e-01, 4.6198e-02),
    13: (84.678, -9.338e-02, 3.3945e-02, -8.9908e-02, 1.8015e-01, -2.4099e-01, 2.0004e-01, -9.7065e-02, 2.4147e-02, -2.0995e-03),
    14: (-50.475, -1.4587e-01, 1.2567e-03, 8.3911e-02, -2.7577e-01, 3.3228e-01, -2.0026e-01, 6.5946e-02, -1.1336e-02, 7.944e-04),
    15: (-25.74, -1.9041e-01, 1.9748e-01, -2.1642e-01, 1.0456e-01, -4.2181e-03, -1.5202e-02, 6.1312e-03, -1.0031e-03, 6.2262e-05),
    16: (21.026, -2.9957e-01, 4.2802e-01, -3.7319e-01, 2.0807e-01, -7.5643e-02, 1.8042e-02, -2.7521e-03, 2.4592e-04, -9.8671e-06),
    17: (28.319, -2.8732e-01, 3.253e-01, -2.6792e-01, 1.5535e-01, -6.2191e-02, 1.6535e-02, -2.7641e-03, 2.6203e-04, -1.0721e-05),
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
