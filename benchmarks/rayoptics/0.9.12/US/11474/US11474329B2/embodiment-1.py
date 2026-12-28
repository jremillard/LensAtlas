"""US11474329B2/embodiment-1: miniature camera lens, 8 elements, 8.998 mm, f/1.93. RayOptics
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
EPD = 8.998 / 1.93
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.052, None),  # 1: stop
    (3.021, 1.257, (1.5444, 55.82)),
    (18.395, 0.147, None),
    (18.498, 0.322, (1.67, 19.39)),
    (5.804, 0.382, None),  # 5
    (9.091, 0.34, (1.5661, 37.71)),
    (11.639, 0.383, None),
    (-165.006, 0.459, (1.6153, 25.94)),
    (311.411, 0.252, None),
    (17.098, 0.38, (1.6153, 25.94)),  # 10
    (54.02, 1.088, None),
    (-9.399, 0.5, (1.5661, 37.71)),
    (-12.098, 0.166, None),
    (3.322, 0.528, (1.5444, 55.82)),
    (4.162, 1.535, None),  # 15
    (-5.318, 0.842, (1.5346, 55.69)),
    (13.717, 0.4, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.379, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.11012, 2.5059e-04, 3.4941e-05, 4.3524e-06, -3.7584e-06, -1.5835e-07, 0.0, 0.0, 0.0, 0.0),
    3: (10.0, -1.5678e-04, 4.7159e-04, -2.4778e-04, 9.2908e-05, -2.6074e-05, 4.9733e-06, -5.2982e-07, 2.2447e-08, 0.0),
    4: (9.9824, 4.5433e-03, 3.9915e-04, 3.4429e-04, -3.6803e-04, 1.5063e-04, -2.7225e-05, 1.802e-06, 0.0, 0.0),
    5: (-4.5412, 9.1409e-03, 5.313e-04, 2.4397e-03, -4.4487e-03, 4.0719e-03, -2.1034e-03, 6.2762e-04, -1.0006e-04, 6.5908e-06),
    6: (8.3923, -8.8602e-03, -1.4462e-03, 3.7533e-03, -4.749e-03, 3.437e-03, -1.4607e-03, 3.7435e-04, -5.2243e-05, 3.0078e-06),
    7: (10.0, -9.9314e-03, 4.2144e-03, -8.8574e-03, 1.0261e-02, -7.3709e-03, 3.3473e-03, -9.1982e-04, 1.4125e-04, -9.3094e-06),
    8: (-90.0, -9.8704e-03, 8.8226e-04, -8.5039e-04, 1.8396e-04, -1.1255e-04, 7.6356e-05, -2.4129e-05, 4.0251e-06, -2.7519e-07),
    9: (-65.0, -1.3928e-02, -2.4017e-03, 2.8015e-03, -1.732e-03, 4.8667e-04, -6.7647e-05, 3.7936e-06, 0.0, 0.0),
    10: (-9.9663, -8.3112e-03, -1.5139e-02, 1.4075e-02, -8.9184e-03, 3.8212e-03, -1.1065e-03, 2.0285e-04, -2.0951e-05, 9.2295e-07),
    11: (-90.0, -1.2815e-03, -1.1126e-02, 7.0569e-03, -3.0104e-03, 8.8669e-04, -1.7926e-04, 2.3578e-05, -1.7774e-06, 5.7348e-08),
    12: (7.3409, 2.8344e-02, -1.5462e-02, 2.5045e-03, 6.3002e-04, -5.1114e-04, 1.3605e-04, -1.8675e-05, 1.3118e-06, -3.6921e-08),
    13: (5.2974, 1.7425e-02, -1.3462e-02, 3.9718e-03, -7.3668e-04, 6.7807e-05, -2.3429e-07, -4.7139e-07, 3.4612e-08, -7.929e-10),
    14: (-5.0048, -1.2146e-02, 1.216e-04, -2.0333e-04, 4.4927e-05, -3.5796e-06, 1.3105e-07, -1.8802e-09, -6.4774e-12, 3.0849e-13),
    15: (-11.791, 1.4473e-03, -2.0047e-03, 1.8608e-04, 7.3751e-06, -3.0154e-06, 2.7561e-07, -1.2335e-08, 2.7748e-10, -2.5034e-12),
    16: (-21.2, -2.906e-02, 6.5044e-03, -7.6923e-04, 5.5611e-05, -2.5603e-06, 7.5429e-08, -1.3784e-09, 1.4252e-11, -6.3849e-14),
    17: (-25.819, -1.7558e-02, 2.6344e-03, -2.4919e-04, 1.4755e-05, -5.5275e-07, 1.3013e-08, -1.8637e-10, 1.5023e-12, -5.4028e-15),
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
