"""US11209624B2/embodiment-1: miniature camera lens, 6 elements, 3.851 mm, f/2.03. RayOptics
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
EPD = 3.851 / 2.03
HALF_FIELD = 40.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (1.745, 0.24, (1.5449, 55.93)),
    (1.927, 0.09, None),
    (2.849, 0.668, (1.5449, 55.93)),
    (-4.0, 0.034, None),  # 5
    (3.255, 0.22, (1.6713, 19.24)),
    (1.681, 0.475, None),
    (19.51, 0.318, (1.651, 21.51)),
    (8.374, 0.322, None),
    (-10.743, 0.591, (1.5449, 55.93)),  # 10
    (-1.237, 0.416, None),
    (-6.382, 0.464, (1.5449, 55.93)),
    (1.607, 0.743, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.2873, -1.4761e-02, -4.2631e-02, -1.7055e-03, -1.8644e-02, -1.6794e-02, 2.3486e-02, -2.242e-03),
    3: (-2.0036, -1.7599e-02, -3.1723e-02, -3.4266e-02, -1.0768e-02, 1.2963e-02, 1.4504e-02, -4.9994e-03),
    4: (-1.6807, 1.0733e-05, 9.9564e-03, -1.2151e-02, 6.0792e-03, 8.1814e-03, 2.172e-03, -5.0915e-03),
    5: (-63.86, -5.5702e-02, 7.7575e-03, 1.9897e-02, -3.3934e-03, -4.2984e-03, -4.7149e-03, 1.3424e-03),
    6: (0.0, -7.2812e-02, 6.7385e-03, 4.0421e-03, -6.6977e-03, 2.5564e-04, 6.5738e-03, -4.5409e-03),
    7: (-7.9095, 4.6474e-02, -8.1673e-03, -1.9056e-02, 1.5756e-02, 1.0687e-02, -1.3319e-02, 4.5888e-03),
    8: (0.0, -1.4502e-01, 6.9613e-02, 1.0361e-02, -2.038e-02, -5.1238e-04, 1.0685e-02, -5.2532e-03),
    9: (0.0, -1.7279e-01, 6.7428e-02, -1.481e-02, 1.0327e-03, 2.5932e-03, 6.1596e-04, -8.6859e-04),
    10: (0.0, -6.9608e-02, -4.9188e-03, 3.4272e-03, 8.1601e-05, 6.2824e-05, 2.0309e-05, -6.6594e-05),
    11: (-3.3694, -3.9752e-02, 1.4145e-02, -5.7085e-04, -2.5728e-04, -9.3797e-06, 2.5598e-06, 1.6146e-06),
    12: (0.0, -1.7836e-02, 2.8148e-03, 2.0709e-04, -2.7908e-06, -3.5802e-06, -7.4989e-07, 1.0021e-07),
    13: (-8.3442, -3.1e-02, 5.2094e-03, -6.428e-04, 1.709e-05, 1.8438e-06, -9.1127e-08, 2.3858e-10),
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
