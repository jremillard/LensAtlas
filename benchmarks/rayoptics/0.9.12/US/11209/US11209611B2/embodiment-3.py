"""US11209611B2/embodiment-3: miniature camera lens, 6 elements, 3.739 mm, f/2.03. RayOptics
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
EPD = 3.739 / 2.03
HALF_FIELD = 40.855

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.045, None),  # 1: stop
    (2.322, 0.256, (1.6713, 19.24)),
    (2.559, 0.033, None),
    (2.722, 0.623, (1.5449, 55.93)),
    (-4.188, 0.03, None),  # 5
    (4.265, 0.315, (1.6713, 19.24)),
    (1.887, 0.412, None),
    (-5.039, 0.337, (1.651, 21.51)),
    (-11.59, 0.237, None),
    (-9.267, 0.541, (1.5449, 55.93)),  # 10
    (-1.228, 0.609, None),
    (-14.158, 0.338, (1.5449, 55.93)),
    (1.592, 0.77, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6299, -6.744e-02, -1.1322e-01, 1.11e-01, 7.2736e-02, -5.8727e-01, 7.5704e-01, -3.1344e-01),
    3: (-1.6751, -9.811e-02, -4.3004e-02, -6.6751e-03, -2.6977e-02, 2.2147e-02, 3.9799e-02, -3.601e-02),
    4: (2.6189, 9.4172e-03, 3.9512e-02, -3.8203e-02, 2.2503e-02, 2.1026e-02, -2.3315e-02, 7.7384e-03),
    5: (-0.16514, 6.5485e-03, -2.1513e-02, 5.4732e-02, 1.0738e-03, -8.6571e-03, -2.0577e-02, 2.7121e-02),
    6: (0.0, -1.2964e-01, -4.4834e-02, 4.1056e-03, 3.5619e-04, 1.9441e-02, -6.7712e-03, 7.8791e-03),
    7: (-6.0049, 1.0699e-02, -4.1255e-02, 2.4061e-02, 6.2012e-03, 9.9436e-04, -1.0523e-02, 5.1223e-03),
    8: (0.91609, -1.2271e-01, 8.4702e-02, 1.0503e-02, -1.2677e-02, -2.9016e-03, 1.7969e-02, -9.9329e-03),
    9: (0.0, -1.8921e-01, 3.6638e-02, 1.0194e-02, -1.9979e-03, -1.8076e-03, 1.537e-03, 2.2296e-03),
    10: (-20.841, -8.1389e-02, -3.9155e-02, 2.4893e-02, 6.1354e-04, -4.2216e-03, -5.7701e-04, 5.8132e-04),
    11: (-3.3419, -4.5509e-02, 2.2366e-02, -2.2879e-03, -1.4368e-03, 4.4046e-04, 3.484e-04, -1.3832e-04),
    12: (0.0, -3.5491e-02, 8.1629e-03, -6.6433e-04, 2.9924e-05, -1.3414e-06, -1.1038e-07, 1.6189e-08),
    13: (-7.6595, -3.4199e-02, 5.8406e-03, -7.6452e-04, 3.8189e-05, -2.9308e-07, -9.6679e-08, 1.0019e-08),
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
