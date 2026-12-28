"""US10775590B2/embodiment-2: miniature camera lens, 6 elements, 4.062 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.062 / 1.9
HALF_FIELD = 40.845

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.238, None),  # 1: stop
    (2.219, 0.227, (1.4693, 38)),
    (2.463, 0.039, None),
    (3.145, 0.448, (1.7449, 55.9)),
    (13.866, 0.047, None),  # 5
    (4.966, 0.534, (2.0373, 23.5)),
    (2.748, 0.228, None),
    (7.97, 0.532, (1.6002, 55.8)),
    (-7.282, 0.413, None),
    (-4.77, 0.276, (1.6198, 21.4)),  # 10
    (-15.747, 0.313, None),
    (1.117, 0.858, (1.4803, 55.7)),
    (1.060546, 0.592, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.595, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11542, 3.333022e-03, 4.893268e-03, -1.7482763e-02, 1.1422419e-02, -8.999381e-03, 3.288848e-03, -2.2e-03),
    3: (2.1005, -3.7360588e-02, -6.0056774e-02, 4.4794241e-02, 9.209554e-03, -1.3123395e-02, 2.091267e-03, -2.441226e-03),
    4: (0.61532, 7.326644e-03, -3.6726512e-02, 1.38087e-03, 3.9977877e-02, -2.3894156e-02, -3.7807e-05, 2.613367e-03),
    5: (-7.5472, -9.548686e-03, 2.2003844e-02, -1.2822004e-01, 7.4963264e-02, 1.6172934e-02, -1.3906741e-02, 1.51e-03),
    6: (13.963, -8.2174101e-02, 1.16586e-03, -4.3824001e-02, -3.2730346e-02, 9.019638e-02, -3.0651887e-02, -1.879308e-03),
    7: (-5.9109, -1.2197025e-02, 2.4231771e-02, -1.3934553e-01, 2.0005369e-01, -1.2655946e-01, 3.4404573e-02, -2.830929e-03),
    8: (35.132, -1.4281792e-02, -2.2160186e-02, 6.9147803e-02, -5.7729485e-02, 2.1807e-05, 2.7392102e-02, -1.18e-02),
    9: (24.02, -2.6645798e-02, -6.9163055e-02, 1.3173748e-01, -9.5566839e-02, 4.2284023e-02, -7.045866e-03, -1.33e-04),
    10: (-65.23, 1.2597569e-01, -2.8589218e-01, 3.9130267e-01, -4.3904774e-01, 3.0499899e-01, -1.16e-01, 1.8042562e-02),
    11: (-3325.7, -8.6048033e-02, 2.0213072e-01, -2.6394389e-01, 1.7499461e-01, -6.505056e-02, 1.2672044e-02, -1e-03),
    12: (-5.0349, -8.6048033e-02, 2.8911475e-02, -3.597751e-03, 1.90411e-05, 4.30488e-05, 2.51872e-06, -9.07e-07),
    13: (-4.2157, -1.2255432e-01, 1.6839193e-02, -2.725017e-03, 1.84e-04, 3.16e-06, -7.09e-07, -1.48e-09),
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
