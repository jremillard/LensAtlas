"""US11892603B2/embodiment-1: miniature camera lens, 8 elements, 8.349 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.349 / 2.4
HALF_FIELD = 20.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.476, None),  # 1: stop
    (3.292, 0.615, (1.5444, 55.82)),
    (14.743, 0.13, None),
    (12.888, 0.3, (1.661, 20.53)),
    (7.206, 0.216, None),  # 5
    (4.118, 0.798, (1.5444, 55.82)),
    (14.112, 0.73, None),
    (-6.102, 0.882, (1.64, 23.54)),
    (25.827, 0.14, None),
    (3.251, 0.278, (1.5661, 37.71)),  # 10
    (4.771, 0.834, None),
    (-8.528, 0.375, (1.5444, 55.82)),
    (-8.775, 0.377, None),
    (-8.707, 0.835, (1.661, 20.53)),
    (-5.288, 0.573, None),  # 15
    (-15.091, 0.379, (1.5346, 55.69)),
    (4.508, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.779, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.095591, -1.6703e-03, 1.0701e-03, -5.8354e-04, 2.7144e-04, -2.183e-04, 1.9685e-04, -9.5016e-05, 2.2133e-05, -2.0541e-06),
    3: (56.179, -9.5153e-03, 1.9247e-02, -2.4821e-02, 1.9483e-02, -9.219e-03, 2.6833e-03, -4.9272e-04, 5.7772e-05, -3.7563e-06),
    4: (-3.4218, -4.1037e-03, 1.944e-02, -3.7595e-02, 3.7228e-02, -2.116e-02, 7.2337e-03, -1.4811e-03, 1.7014e-04, -8.665e-06),
    5: (-0.51984, 5.4268e-03, -9.3902e-04, -2.0538e-02, 3.2231e-02, -2.3482e-02, 9.7676e-03, -2.3958e-03, 3.2501e-04, -1.8924e-05),
    6: (0.67998, 2.7978e-03, -7.8501e-03, -4.2642e-04, 1.0543e-02, -9.977e-03, 4.7672e-03, -1.3094e-03, 1.9708e-04, -1.2769e-05),
    7: (-41.931, -8.8226e-03, -3.8874e-03, 3.2551e-03, 1.0036e-03, -1.9625e-03, 1.1339e-03, -3.4594e-04, 5.1478e-05, -2.9097e-06),
    8: (3.9117, 4.4421e-03, -1.0711e-02, 9.8218e-03, -4.8574e-03, 1.1766e-03, 1.6007e-04, -2.3908e-04, 7.0411e-05, -7.0728e-06),
    9: (-59.416, -2.5339e-03, -1.8746e-02, 3.2042e-02, -2.8723e-02, 1.5983e-02, -5.2851e-03, 8.7011e-04, -2.9298e-05, -5.8945e-06),
    10: (-18.781, 2.8006e-02, -7.4441e-02, 8.2071e-02, -5.9637e-02, 2.7629e-02, -6.4397e-03, 8.1105e-05, 2.609e-04, -3.6262e-05),
    11: (-24.603, 8.6013e-03, -2.7407e-02, 2.2362e-02, -4.2587e-03, -8.0751e-03, 8.8978e-03, -4.04e-03, 8.8601e-04, -7.6747e-05),
    12: (20.958, 2.2882e-02, -4.0187e-02, 2.9974e-02, -1.5056e-02, 5.758e-03, -3.0675e-03, 1.5963e-03, -4.6002e-04, 5.1969e-05),
    13: (16.621, 4.079e-02, -6.5045e-02, 3.787e-02, -8.0471e-03, -3.7337e-03, 2.7562e-03, -6.3968e-04, 4.7641e-05, 1.2311e-06),
    14: (14.964, 1.6331e-02, -4.8791e-02, 2.7089e-02, -1.3295e-02, 8.094e-03, -4.4185e-03, 1.4985e-03, -2.6983e-04, 1.9808e-05),
    15: (3.6523, 1.5399e-02, -2.6351e-02, 1.0313e-02, -1.9228e-03, 1.955e-04, -5.7713e-05, 2.1879e-05, -3.5503e-06, 2.0939e-07),
    16: (26.027, -4.5113e-02, 1.0425e-02, -6.2915e-03, 4.7172e-03, -1.85e-03, 3.9861e-04, -4.841e-05, 3.1272e-06, -8.3986e-08),
    17: (-29.264, -3.2287e-02, 5.3662e-03, -9.5009e-05, -1.0583e-04, -3.3906e-06, 6.1558e-06, -1.0934e-06, 8.6439e-08, -2.7253e-09),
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
