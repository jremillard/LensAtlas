"""US10281680B1/embodiment-3: miniature camera lens, 6 elements, 4.326 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.326 / 2.2
HALF_FIELD = 42.125

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.25, None),  # 1: stop
    (1.665, 0.555, (1.5439, 55.95)),
    (16.667, 0.053, None),
    (7.396, 0.246, (1.6448, 22.44)),
    (2.863, 0.482, None),  # 5
    (-9.823, 0.316, (1.741, 52.64)),
    (-4.656, 0.386, None),
    (-3.774, 0.344, (1.6355, 23.97)),
    (-9.741, 0.35, None),
    (3.568, 0.629, (1.741, 52.64)),  # 10
    (-25.005, 0.68, None),
    (-1.383, 0.353, (1.5352, 56.12)),
    (-10.77, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.2439, 5.4239e-03, 4.7214e-03, -3.6407e-02, -1.5802e-03, 1.1236e-02, 2.2898e-02, -3.4326e-02),
    3: (161.61, -1.1048e-01, 1.1985e-01, -4.9875e-02, -5.8433e-02, 6.5158e-03, 2.2658e-02, -1.1371e-02),
    4: (39.206, -1.3537e-01, 2.1035e-01, -6.666e-02, -4.9869e-02, -5.5127e-03, 1.9347e-02, 3.6507e-03),
    5: (5.1999, -5.255e-02, 9.5973e-02, -1.7502e-02, 6.3664e-03, -3.9517e-02, 4.3282e-02, -2.0332e-02),
    6: (0.0, -9.9971e-02, -2.7083e-02, -5.2244e-04, -2.1621e-02, 5.1082e-02, 8.7938e-03, -9.8751e-03),
    7: (-7.3323, -8.497e-02, -2.9493e-02, 4.895e-03, 1.8257e-02, -7.8232e-03, 5.2725e-03, 9.6109e-04),
    8: (-35.719, -1.0721e-01, 7.423e-02, -1.2154e-02, -1.3581e-03, 1.5178e-03, -1.3254e-03, 2.6965e-04),
    9: (-24.188, -1.1262e-01, 6.1425e-02, -2.4971e-03, -2.3023e-03, -2.9054e-04, 1.3133e-04, 3.5033e-07),
    10: (-0.65566, -6.9395e-02, 2.0156e-03, 7.2099e-04, -8.6957e-04, 5.9861e-04, -1.9221e-04, 2.1537e-05),
    11: (0.0, 1.7146e-02, -2.7614e-02, 8.9701e-03, -1.5771e-03, 1.7204e-04, -1.5145e-05, 7.7558e-07),
    12: (-1.9995, 2.1058e-02, -1.5811e-02, 5.8107e-03, -9.9051e-04, 8.9652e-05, -4.2304e-06, 8.3454e-08),
    13: (0.2878, 6.638e-03, -7.9469e-03, 2.6544e-03, -5.1431e-04, 5.237e-05, -2.6821e-06, 5.9589e-08),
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
