"""US10222593B1/embodiment-1: miniature camera lens, 6 elements, 3.664 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.664 / 2.2
HALF_FIELD = 38.865

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.693, 0.235, (1.5352, 56.09)),
    (1.792, 0.041, None),
    (1.162, 0.2, (1.618, 63.4)),
    (1.774, 0.289, None),  # 5
    (2.756, 0.263, (2.0018, 19.32)),
    (1.898, 0.101, None),
    (7.558, 0.846, (1.5352, 56.09)),
    (-1.932, 0.912, None),
    (-1.975, 0.389, (1.5352, 56.09)),  # 10
    (-1.026, 0.119, None),
    (3.743, 0.558, (1.5352, 56.09)),
    (0.864, 0.501, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.8113, -1.6141e-02, 1.1335e-01, -1.2115e-01, 1.1746e-01, 5.8489e-02, -8.4384e-02, 5.2483e-02),
    3: (-15.086, -1.9117e-01, 1.8652e-01, 2.2019e-01, -3.7208e-01, 3.5629e-02, 2.7624e-01, 1.8721e-02),
    4: (0.16676, -3.4795e-01, 1.5294e-01, -2.6048e-01, -1.7097e-01, 1.4453e-01, 2.4295e-01, -1.6967e-01),
    5: (0.77286, 1.2846e-01, -2.9591e-01, -1.3501e-02, 2.482e-02, 5.7609e-02, -3.166e-03, -4.0889e-02),
    6: (0.7616, -2.2075e-01, 9.5981e-02, 2.9116e-03, 7.3351e-04, -2.9375e-02, -2.4495e-02, 1.4446e-02),
    7: (0.083872, -2.4476e-01, 1.2576e-01, -4.4781e-02, -5.623e-03, -3.8027e-03, 2.5917e-03, 1.762e-03),
    8: (-65.238, 4.1863e-02, -1.0061e-02, -1.6924e-02, 1.7513e-03, 4.7972e-03, 5.6206e-04, -7.7672e-04),
    9: (-0.86471, -5.9472e-03, 5.1722e-04, -3.946e-03, 4.373e-05, 6.654e-04, 2.6151e-04, -9.7679e-05),
    10: (-9.7668, 2.4763e-02, -3.5204e-03, -2.7908e-03, 4.3011e-04, 2.9891e-05, -1.5306e-04, 6.763e-06),
    11: (-4.3535, 2.0068e-02, -5.6773e-03, 4.7425e-03, -5.0203e-04, -1.1997e-04, 1.3839e-06, 2.2874e-07),
    12: (-10.797, -1.2512e-01, 1.9905e-02, -8.6383e-04, 1.2084e-04, 8.7457e-05, 1.2017e-05, -9.8914e-06),
    13: (-4.7251, -5.3392e-02, 1.2906e-02, -2.058e-03, 1.0723e-04, 1.3272e-05, -2.1707e-06, 7.2053e-08),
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
