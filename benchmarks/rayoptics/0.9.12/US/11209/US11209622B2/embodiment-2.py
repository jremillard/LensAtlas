"""US11209622B2/embodiment-2: miniature camera lens, 6 elements, 3.938 mm, f/2.03. RayOptics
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
EPD = 3.938 / 2.03
HALF_FIELD = 39.355

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (2.146, 0.22, (1.6713, 19.24)),
    (2.444, 0.03, None),
    (3.359, 0.659, (1.5449, 55.93)),
    (-4.425, 0.178, None),  # 5
    (91.209, 0.22, (1.6713, 19.24)),
    (3.069, 0.376, None),
    (3.611, 0.446, (1.651, 21.51)),
    (4.651, 0.405, None),
    (-31.022, 0.569, (1.5449, 55.93)),  # 10
    (-1.303, 0.387, None),
    (-4.223, 0.39, (1.5449, 55.93)),
    (1.613, 0.793, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.6803, -2.6951e-02, -3.7422e-02, -4.0623e-04, -1.2184e-02, -6.3043e-03, 2.9663e-02, -1.3342e-02),
    3: (-3.6353, -3.2509e-02, -1.2893e-02, -6.9526e-03, -2.046e-03, 5.8074e-03, 4.3216e-03, -3.8028e-03),
    4: (0.95557, -3.7225e-03, 2.7356e-02, -1.3393e-03, -3.7774e-05, -5.1447e-03, -3.1423e-03, 2.2642e-03),
    5: (-0.48546, 3.727e-03, -3.0227e-02, 9.6775e-03, 3.2659e-03, -6.5895e-04, -1.3184e-03, 3.009e-04),
    6: (0.0, -4.2799e-02, -3.9504e-03, 1.0162e-02, 6.6486e-03, 1.4313e-03, -5.6444e-04, -3.2063e-04),
    7: (-11.429, -8.8635e-03, 6.1782e-03, 1.1901e-02, -6.2969e-04, -1.0922e-03, 5.5975e-04, 1.1134e-03),
    8: (0.0, -4.8301e-02, 1.125e-02, 4.286e-04, -6.0535e-04, -2.4172e-04, -6.1824e-05, 8.1242e-07),
    9: (0.0, -5.0749e-02, 8.3723e-04, 1.2495e-03, 2.3337e-04, -1.239e-04, -4.3314e-05, -4.991e-06),
    10: (0.0, -3.2543e-02, -4.4161e-03, -1.3761e-03, -7.0387e-04, -7.8099e-05, 3.2553e-05, 4.2053e-05),
    11: (-3.9688, -2.381e-02, 1.0084e-02, 9.7332e-04, -1.0045e-04, -2.7217e-05, -6.0503e-06, 1.61e-07),
    12: (0.0, -1.6721e-02, 2.6269e-03, 2.2638e-04, 2.0314e-05, -7.333e-07, -4.5461e-07, -7.423e-08),
    13: (-9.6693, -2.6453e-02, 2.9408e-03, -3.187e-04, -6.4854e-06, 9.7667e-07, 1.2538e-07, -4.4079e-09),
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
