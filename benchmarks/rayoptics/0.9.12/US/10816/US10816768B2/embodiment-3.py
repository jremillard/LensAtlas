"""US10816768B2/embodiment-3: miniature camera lens, 6 elements, 3.659 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.659 / 2.2
HALF_FIELD = 39.235

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.872, 0.22, (1.959, 17.471)),
    (1.45, 0.035, None),
    (1.315, 0.504, (1.545, 55.987)),
    (5.183, 0.171, None),  # 5
    (2.396, 0.258, (1.64, 23.529)),
    (2.316, 0.302, None),
    (-7.098, 0.48, (1.535, 56.093)),
    (-2.234, 0.397, None),
    (-0.895, 0.259, (1.661, 20.373)),  # 10
    (-1.089, 0.035, None),
    (1.704, 0.87, (1.535, 56.093)),
    (1.168, 0.863, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.29926, -1.0737e-01, 4.2663e-02, -3.416e-02, -2.374e-02, 9.9393e-03, 1.0238e-01, -8.5313e-02),
    3: (-3.4397, -1.6722e-01, 1.7831e-01, -8.946e-03, -2.4391e-01, 1.0163e-01, 3.9749e-01, -3.493e-01),
    4: (0.59767, -3.1671e-01, 3.1728e-01, -1.7934e-01, -1.3113e-01, 1.1633e-01, 1.4032e-01, -1.731e-01),
    5: (-80.848, -3.5241e-02, 4.8493e-03, -5.7865e-02, -2.2832e-02, 9.4383e-02, 1.3255e-02, -2.1632e-02),
    6: (-3.2504, -1.9151e-01, -2.4634e-02, -8.6554e-02, 6.375e-02, 9.7987e-02, -4.584e-02, 2.6509e-02),
    7: (-1.3051, -9.5059e-02, -6.9475e-02, 5.7711e-02, 8.0503e-02, -5.601e-02, -7.8408e-02, 1.0073e-01),
    8: (0.0, -8.789e-02, 1.6925e-03, 2.6384e-02, 1.8392e-03, -3.1635e-03, -5.6136e-03, -1.883e-02),
    9: (2.4423, -1.0071e-01, 4.9725e-02, 1.6108e-02, 3.5866e-03, 5.8441e-03, 3.1099e-03, -1.6411e-03),
    10: (-4.3849, -8.4706e-02, 8.9808e-03, 2.3944e-03, -3.2177e-03, -2.8273e-03, -6.7721e-04, 1.3573e-03),
    11: (-3.2942, 1.2204e-02, -2.5793e-02, 3.8932e-04, 9.5083e-04, 2.1919e-04, 8.9556e-05, -3.7442e-05),
    12: (-12.467, -1.0224e-01, 1.624e-02, 1.5538e-04, -3.8871e-05, 1.3945e-05, -2.4858e-06, -5.5274e-07),
    13: (-5.5322, -4.3583e-02, 8.432e-03, -1.203e-03, 5.591e-05, -2.8237e-06, 3.3053e-07, 4.219e-08),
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
