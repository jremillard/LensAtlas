"""US10203482B2/example-2: miniature camera lens, 6 elements, 4.27 mm, f/2.21. RayOptics 0.9.12.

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
EPD = 4.27 / 2.21
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.297, None),  # 1: stop
    (1.629, 0.6, (1.5443, 55.86)),
    (6.334, 0.071, None),
    (6.327, 0.241, (1.6503, 21.54)),
    (3.137, 0.283, None),  # 5
    (6.186, 0.457, (1.5348, 55.66)),
    (25.405, 0.381, None),
    (-6.854, 0.356, (1.6391, 23.25)),
    (-22.061, 0.182, None),
    (10.585, 0.558, (1.5348, 55.66)),  # 10
    (-1.537, 0.087, None),
    (-11.818, 0.588, (1.5348, 55.66)),
    (1.222, 0.35, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.657, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -7.815e-03, 2.576e-02, -8.765e-02, 1.083e-01, -5.921e-02, 0.0, 0.0),
    3: (0.0, -2.319e-01, 4.416e-01, -4.096e-01, 1.188e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.345e-01, 7.644e-01, -7.303e-01, 2.759e-01, -1.226e-02, 0.0, 0.0),
    5: (0.0, -2.022e-01, 5.221e-01, -5.23e-01, 2.994e-01, -6.143e-02, 0.0, 0.0),
    6: (0.0, -1.591e-01, 1.377e-01, -1.759e-01, 1.874e-01, -5.946e-02, 0.0, 0.0),
    7: (0.0, -8.082e-02, -3.405e-02, 6.154e-02, -4.191e-02, 2.316e-02, 0.0, 0.0),
    8: (0.0, -6.385e-02, 1.468e-02, -9.821e-03, -1.241e-02, 2.115e-02, -8.496e-03, 0.0),
    9: (0.0, -1.386e-01, 1.447e-01, -1.928e-01, 1.788e-01, -9.057e-02, 2.335e-02, -2.443e-03),
    10: (0.0, 2.334e-03, -1.531e-02, -9.872e-03, 2.639e-03, 0.0, 0.0, 0.0),
    11: (-9.875, 7.014e-02, -1.45e-02, -6.908e-03, -2.369e-03, 3.256e-03, -8.499e-04, 6.955e-05),
    12: (0.0, -1.041e-01, 2.231e-02, 1.032e-02, -5.034e-03, 7.695e-04, -4.072e-05, -4.526e-08),
    13: (-7.946, -8.367e-02, 3.971e-02, -1.508e-02, 3.748e-03, -5.7e-04, 4.715e-05, -1.601e-06),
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
