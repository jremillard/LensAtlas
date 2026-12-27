"""US11754811B2/embodiment-2: miniature camera lens, 8 elements, 9.137 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 9.137 / 2.2
HALF_FIELD = 23.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.6, None),  # 1: stop
    (3.228, 0.955, (1.5444, 55.82)),
    (-922.222, 0.223, None),
    (-22.551, 0.255, (1.67, 19.39)),
    (-9.826, 0.109, None),  # 5
    (11.924, 0.302, (1.67, 19.39)),
    (3.312, 1.441, None),
    (8.638, 0.291, (1.67, 19.39)),
    (10.21, 0.671, None),
    (8.987, 0.658, (1.5346, 55.7)),  # 10
    (27.145, 1.089, None),
    (-61.959, 0.684, (1.5844, 28.22)),
    (-12.661, 0.499, None),
    (5.959, 0.436, (1.5346, 55.7)),
    (2.601, 0.531, None),  # 15
    (-6.292, 0.357, (1.5346, 55.7)),
    (-10.339, 0.62, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.235, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.2204, 7.3664e-04, 1.7329e-05, -1.4733e-06, 2.7741e-06, -1.041e-06, 1.2302e-07, -6.6076e-09, 1.6844e-10, -1.6601e-12),
    3: (90.0, 1.0301e-03, 3e-04, -2.0084e-04, 5.3892e-05, -8.4401e-06, 7.7801e-07, -4.1277e-08, 1.1634e-09, -1.3465e-11),
    4: (89.99, -3.4887e-03, 2.369e-03, -1.8462e-03, 7.1816e-04, -1.5023e-04, 1.6622e-05, -7.5238e-07, 0.0, 0.0),
    5: (-77.681, -1.6574e-03, -1.3194e-03, -1.6808e-05, 1.676e-04, -4.4064e-05, 2.6916e-06, 4.0034e-07, -4.729e-08, 0.0),
    6: (-22.985, 7.8423e-04, -6.8524e-04, 1.1392e-03, -4.1939e-04, 1.0045e-04, -1.8147e-05, 1.6231e-06, 0.0, 0.0),
    7: (-2.9255, -4.7049e-03, 8.1474e-03, -4.5444e-03, 4.363e-03, -3.3853e-03, 1.7344e-03, -5.3789e-04, 9.0871e-05, -6.3814e-06),
    8: (5.9685, -1.2716e-02, 2.6632e-03, -1.9203e-03, 1.038e-03, -2.7052e-04, 3.8456e-05, -2.4522e-06, 0.0, 0.0),
    9: (-11.34, -1.4861e-02, 5.1933e-03, -5.2052e-03, 4.1375e-03, -2.1051e-03, 7.0858e-04, -1.4835e-04, 1.737e-05, -8.6943e-07),
    10: (-1.5041, -1.4122e-02, 4.9795e-04, 6.7798e-04, -3.9103e-04, 1.0082e-04, -1.1395e-05, 4.3392e-07, 0.0, 0.0),
    11: (-72.179, -1.5278e-02, -5.9437e-04, 8.0518e-04, -1.9676e-04, -2.9238e-05, 1.9161e-05, -2.834e-06, 1.3408e-07, 0.0),
    12: (-89.749, -6.3963e-03, -9.8178e-03, 4.0051e-03, -1.4257e-03, 4.0979e-04, -8.9646e-05, 1.126e-05, -5.5853e-07, 0.0),
    13: (6.5289, -1.698e-03, -9.6131e-03, 3.7437e-03, -9.2822e-04, 1.7014e-04, -2.7237e-05, 3.5845e-06, -3.0296e-07, 1.1601e-08),
    14: (-51.081, -6.9651e-02, 9.1108e-03, -1.8231e-03, 1.3384e-03, -5.2517e-04, 1.0612e-04, -1.16e-05, 6.2692e-07, -1.2406e-08),
    15: (-10.591, -4.8742e-02, 7.386e-03, 5.1117e-04, -6.6748e-04, 1.6027e-04, -1.9557e-05, 1.3514e-06, -5.0291e-08, 7.828e-10),
    16: (2.4383, -3.159e-02, 3.1059e-02, -1.2128e-02, 2.7152e-03, -4.2033e-04, 4.6367e-05, -3.3544e-06, 1.3823e-07, -2.4194e-09),
    17: (7.0305, -2.9348e-02, 2.4427e-02, -8.2765e-03, 1.6094e-03, -2.0173e-04, 1.6807e-05, -9.0627e-07, 2.8693e-08, -4.0328e-10),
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
