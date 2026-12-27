"""US11754810B2/embodiment-1: miniature camera lens, 7 elements, 6.227 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 6.227 / 1.8
HALF_FIELD = 41.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.78, None),  # 1: stop
    (2.26, 0.902, (1.5267, 76.61)),
    (6.322, 0.331, None),
    (9.188, 0.366, (1.67, 19.39)),
    (5.973, 0.247, None),  # 5
    (12.036, 0.383, (1.5444, 55.82)),
    (27.992, 0.241, None),
    (101.541, 0.375, (1.67, 19.39)),
    (16.111, 0.465, None),
    (24.425, 0.496, (1.5661, 37.71)),  # 10
    (66.484, 0.445, None),
    (2.889, 0.58, (1.5346, 55.69)),
    (7.879, 0.799, None),
    (-3.771, 0.5, (1.5346, 55.69)),
    (7.084, 0.188, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.556, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.22519, 2.23e-03, 2.075e-03, -3.1607e-03, 4.3908e-03, -3.7673e-03, 2.0495e-03, -6.8751e-04, 1.2981e-04, -1.0746e-05),
    3: (-27.365, 9.4424e-03, -3.7548e-03, 3.4235e-04, 6.1515e-04, -4.0698e-04, -7.906e-06, 8.831e-05, -3.1621e-05, 3.4032e-06),
    4: (26.066, -1.8793e-02, 5.1095e-03, -5.4961e-03, 9.4254e-03, -8.5211e-03, 4.6759e-03, -1.5176e-03, 2.6775e-04, -1.9844e-05),
    5: (-26.207, 5.0186e-03, -2.0971e-04, 2.486e-03, -3.2386e-03, 8.2772e-03, -9.2913e-03, 5.6774e-03, -1.8073e-03, 2.4325e-04),
    6: (-99.9, -3.2057e-03, -6.8072e-03, -3.0679e-03, 2.6908e-03, -1.1292e-03, -3.9033e-04, 6.7965e-04, -2.6328e-04, 3.6206e-05),
    7: (-54.432, -1.5732e-02, -1.2816e-03, 5.7804e-03, -2.3507e-02, 2.9337e-02, -2.0634e-02, 8.3132e-03, -1.7224e-03, 1.3523e-04),
    8: (99.9, -5.5523e-02, 1.5614e-02, -1.8516e-02, 2.0771e-02, -2.0774e-02, 1.4516e-02, -6.622e-03, 1.7948e-03, -2.1638e-04),
    9: (-99.99, -4.7997e-02, 1.4213e-02, -9.4606e-03, 3.9069e-03, -2.5812e-04, -7.2876e-04, 4.3386e-04, -1.0328e-04, 9.1213e-06),
    10: (14.71, -4.4024e-02, 2.1976e-02, -1.7359e-02, 8.0828e-03, -2.3367e-03, 1.4056e-04, 1.3114e-04, -3.8438e-05, 3.3746e-06),
    11: (99.9, -7.9753e-02, 4.0326e-02, -2.3476e-02, 1.1341e-02, -4.0846e-03, 9.7829e-04, -1.4079e-04, 1.0901e-05, -3.4915e-07),
    12: (-6.9434, -1.4162e-02, -3.5243e-03, -1.0664e-03, 6.3098e-04, -1.1296e-04, 1.0876e-05, -6.1659e-07, 1.9563e-08, -2.6949e-10),
    13: (2.7061, 1.211e-02, -1.3817e-02, 2.9597e-03, -2.6928e-04, -1.9292e-06, 3.021e-06, -3.0915e-07, 1.3848e-08, -2.3937e-10),
    14: (-0.586, -3.9527e-02, 1.8679e-02, -3.9709e-03, 5.5007e-04, -5.1487e-05, 3.1894e-06, -1.2442e-07, 2.7572e-09, -2.6393e-11),
    15: (-60.006, -3.1252e-02, 9.0883e-03, -1.7475e-03, 2.1966e-04, -1.8623e-05, 1.0524e-06, -3.747e-08, 7.5057e-10, -6.3837e-12),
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
