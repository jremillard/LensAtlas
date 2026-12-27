"""US12025776B2/embodiment-2: miniature camera lens, 5 elements, 3.537 mm, f/2.05. RayOptics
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
EPD = 3.537 / 2.05
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.29, None),  # 1: stop
    (1.294, 0.645, (1.5439, 55.95)),
    (6.406, 0.044, None),
    (14.313, 0.242, (1.6504, 21.51)),
    (3.494, 0.322, None),  # 5
    (9.046, 0.3, (1.6504, 21.51)),
    (7.418, 0.307, None),
    (-5.972, 0.743, (1.5439, 55.95)),
    (-1.05, 0.305, None),
    (-3.741, 0.28, (1.5348, 56)),  # 10
    (1.382, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.272, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.085254, -1.7166e-02, 8.3096e-02, -4.3054e-01, 1.1933e+00, -1.861e+00, 1.4677e+00, -4.824e-01),
    3: (36.719, -2.4794e-01, 1.5685e-01, 1.3829e+00, -3.7221e+00, 3.3204e+00, -7.5475e-01, -3.2945e-01),
    4: (206.26, -2.6484e-01, 5.325e-01, 9.5232e-01, -4.0682e+00, 5.0242e+00, -2.5875e+00, 3.8805e-01),
    5: (10.279, -7.3977e-02, 2.4681e-01, 1.1658e+00, -5.779e+00, 1.2433e+01, -1.3734e+01, 6.4373e+00),
    6: (81.314, -2.6328e-01, 6.4177e-03, 5.5669e-02, 7.8189e-01, -3.5448e+00, 5.6137e+00, -3.304e+00),
    7: (29.205, -1.9339e-01, 6.7145e-03, 6.1179e-02, -3.282e-02, 1.5287e-02, 1.292e-02, -1.2481e-02),
    8: (0.69093, 9.1122e-03, -1.2183e-01, 6.9887e-02, 2.7627e-02, -2.4581e-02, 2.8051e-04, 1.6053e-03),
    9: (-5.3455, -1.6015e-01, 2.4519e-01, -3.7475e-01, 3.5486e-01, -1.7144e-01, 4.0213e-02, -3.6839e-03),
    10: (-0.84716, -1.0076e-01, -3.2495e-02, 6.5509e-02, -2.4595e-02, 3.7446e-03, -1.7939e-04, -4.9258e-06),
    11: (-9.899, -1.3917e-01, 7.6866e-02, -3.5149e-02, 1.09e-02, -2.1757e-03, 2.5052e-04, -1.2277e-05),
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
