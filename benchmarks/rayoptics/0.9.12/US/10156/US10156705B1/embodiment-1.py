"""US10156705B1/embodiment-1: miniature camera lens, 6 elements, 4.467 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.467 / 2.2
HALF_FIELD = 41.125

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.706, 0.594, (1.5439, 55.95)),
    (9.923, 0.049, None),
    (6.143, 0.272, (1.6448, 22.44)),
    (2.874, 0.477, None),  # 5
    (-102.719, 0.496, (1.5439, 55.95)),
    (-6.376, 0.241, None),
    (-3.768, 0.39, (1.6355, 23.97)),
    (-9.945, 0.322, None),
    (3.192, 0.463, (1.713, 53.87)),  # 10
    (1034.207, 0.92, None),
    (-1.397, 0.25, (1.5352, 56.12)),
    (-8.262, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.165, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.29548, 6.1024e-03, 7.7318e-04, -1.7171e-02, 4.3042e-03, -4.3389e-03, 6.3616e-03, -9.9233e-03),
    3: (44.08, -1.242e-01, 1.1162e-01, -3.7512e-02, -4.1351e-02, 4.1382e-03, 7.1324e-03, -1.4278e-03),
    4: (24.451, -1.4098e-01, 1.8508e-01, -6.4675e-02, -3.2846e-02, 4.054e-03, 1.2035e-02, -6.9269e-04),
    5: (5.0169, -4.437e-02, 8.8341e-02, -4.1014e-02, 1.2408e-02, -2.4266e-02, 5.2107e-02, -2.9581e-02),
    6: (0.0, -7.2755e-02, -1.8135e-02, -1.2091e-02, -1.9138e-02, 2.9095e-02, -2.0389e-02, 1.4717e-02),
    7: (-49.006, -7.3862e-02, -2.7195e-02, 7.1416e-03, 6.3695e-03, -1.3125e-02, 8.0858e-03, -6.5173e-04),
    8: (-38.518, -1.1547e-01, 7.6259e-02, -1.5141e-02, -4.6834e-04, 2.2267e-03, -1.2921e-03, 1.798e-04),
    9: (-7.5846, -1.1808e-01, 5.8322e-02, -1.0805e-03, -2.0733e-03, -3.0857e-04, 1.1375e-04, -1.6347e-06),
    10: (-1.3884, -5.9061e-02, 1e-03, -2.3297e-04, -9.0389e-04, 5.936e-04, -1.9188e-04, 2.3173e-05),
    11: (0.0, 2.8076e-02, -3.0748e-02, 8.9538e-03, -1.6155e-03, 1.7762e-04, -1.4343e-05, 7.7799e-07),
    12: (-1.597, 2.38e-02, -1.5543e-02, 5.8218e-03, -9.9123e-04, 8.9466e-05, -4.2396e-06, 8.5576e-08),
    13: (-42.076, 3.6974e-03, -8.2744e-03, 2.6954e-03, -5.1304e-04, 5.2813e-05, -2.6895e-06, 6.0223e-08),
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
