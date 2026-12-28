"""US11194131B2/embodiment-2: miniature camera lens, 7 elements, 4.2 mm, f/1.66. RayOptics 0.9.12.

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
EPD = 4.2 / 1.66
HALF_FIELD = 39.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.429, None),  # 1: stop
    (1.9, 0.605, (1.5441, 55.93)),
    (4.528, 0.125, None),
    (7.06, 0.333, (1.5441, 55.93)),
    (15.66, 0.025, None),  # 5
    (2.797, 0.228, (1.6713, 19.24)),
    (2.227, 0.397, None),
    (24.252, 0.453, (1.5441, 55.93)),
    (-6.991, 0.293, None),
    (-2.207, 0.27, (1.8091, 25.27)),  # 10
    (-3.338, 0.06, None),
    (3.259, 0.508, (1.5441, 55.93)),
    (3.545, 0.275, None),
    (2.682, 0.943, (1.883, 40.76)),
    (2.189, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.476, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.13511, -3.9698e-03, 1.5002e-03, -3.1782e-03, 0.0, 0.0, 0.0, 0.0),
    3: (-1.234, -2.4161e-02, -1.5063e-02, 1.0208e-02, 0.0, 0.0, 0.0, 0.0),
    4: (9.9999, -7.3558e-03, -4.3247e-02, 3.9059e-02, -1.0367e-02, 0.0, 0.0, 0.0),
    5: (10.0, -4.4128e-02, 2.0203e-02, -1.5959e-02, 2.8748e-03, 0.0, 0.0, 0.0),
    6: (-5.3029, -9.1391e-02, 4.1494e-02, -2.7858e-02, 1.3943e-02, 0.0, 0.0, 0.0),
    7: (2.0135, -9.7318e-02, 8.3116e-03, -2.2416e-03, 1.6979e-03, 0.0, 0.0, 0.0),
    8: (-7.2578, -1.5787e-02, -5.2568e-03, -5.0159e-02, 7.8936e-02, -6.8151e-02, 2.049e-02, 0.0),
    9: (-12.941, -4.2637e-02, -1.7852e-02, 1.404e-02, -1.5917e-02, 5.5861e-03, 0.0, 0.0),
    10: (0.89441, -7.3357e-02, 9.8503e-02, -8.3394e-02, 7.6282e-02, -3.3533e-02, 6.9623e-03, -7.2237e-04),
    11: (-1.8922, -1.5385e-01, 1.4445e-01, -1.0761e-01, 6.6965e-02, -2.129e-02, 2.4732e-03, 0.0),
    12: (0.48632, -5.841e-02, 1.5935e-02, -1.2883e-02, 2.0634e-03, 2.4571e-04, -5.1402e-05, 0.0),
    13: (-0.42578, -3.2663e-02, 2.0643e-02, -1.608e-02, 5.7461e-03, -1.0923e-03, 1.0688e-04, -4.181e-06),
    14: (-0.40633, -1.5466e-01, 4.8968e-02, -8.4789e-03, 6.0093e-04, 2.3602e-05, -5.9382e-06, 2.4181e-07),
    15: (-0.5743, -1.3124e-01, 4.39e-02, -1.2386e-02, 2.2884e-03, -2.5528e-04, 1.5496e-05, -3.9446e-07),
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
