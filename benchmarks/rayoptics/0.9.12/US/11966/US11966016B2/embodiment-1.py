"""US11966016B2/embodiment-1: wide-angle lens, 6 elements, 1.782 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 1.782 / 2.4
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.778, None),  # 1: stop
    (-6.271, 0.226, (1.5444, 55.82)),
    (2.418, 0.521, None),
    (2.194, 0.644, (1.5444, 55.82)),
    (-1.09, 0.12, None),  # 5
    (5.279, 0.213, (1.64, 23.54)),
    (1.607, 0.199, None),
    (-3.58, 0.614, (1.5444, 55.82)),
    (-1.298, 0.032, None),
    (-11.064, 0.502, (1.5444, 55.82)),  # 10
    (-1.258, 0.035, None),
    (1.777, 0.323, (1.64, 23.54)),
    (0.64, 0.543, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.214, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (36.964, 9.9103e-01, -1.9122e+00, 3.4211e+00, -4.1727e+00, 2.8072e+00, -1.0381e+00, 2.1229e-01),
    3: (4.0678, 1.304e+00, -6.1657e-01, -9.4901e+00, 7.3716e+01, -2.2124e+02, 2.9728e+02, -1.6043e+02),
    4: (-5.3918, 1.5905e-01, -3.0749e+00, 5.1636e+01, -5.6476e+02, 3.418e+03, -1.1019e+04, 1.4601e+04),
    5: (-13.932, -1.2753e+00, 4.6147e+00, -2.2976e+01, 8.54e+01, -2.1785e+02, 2.9561e+02, -1.6236e+02),
    6: (50.02, -4.3793e-01, -1.6404e+00, 9.481e+00, -3.222e+01, 6.3321e+01, -8.7667e+01, 6.5949e+01),
    7: (-15.05, 1.7062e-01, -2.3072e+00, 1.0545e+01, -2.7969e+01, 4.2667e+01, -3.4919e+01, 1.2129e+01),
    8: (8.779, 4.7828e-01, -1.2094e+00, 2.8986e+00, -3.6252e+00, 1.6573e+00, 4.6479e-01, -5.0615e-01),
    9: (-4.3093, 7.3259e-01, -4.2863e+00, 9.592e+00, -1.1795e+01, 8.7419e+00, -3.655e+00, 6.4796e-01),
    10: (65.839, 9.2224e-01, -3.2961e+00, 4.4365e+00, -2.4596e+00, -8.5024e-02, 5.8244e-01, -1.5263e-01),
    11: (-1.631, 1.3639e+00, -3.9163e+00, 5.7412e+00, -4.8635e+00, 2.3919e+00, -6.422e-01, 7.3727e-02),
    12: (-2.3101, 2.5668e-01, -3.5858e+00, 7.3698e+00, -7.5842e+00, 4.2306e+00, -1.2113e+00, 1.3951e-01),
    13: (-1.721, -9.3948e-01, 1.046e+00, -7.14e-01, 3.033e-01, -7.9226e-02, 1.1522e-02, -6.9878e-04),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
