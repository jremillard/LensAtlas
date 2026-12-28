"""US11209613B2/embodiment-3: miniature camera lens, 6 elements, 3.228 mm, f/2.21. RayOptics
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
EPD = 3.228 / 2.21
HALF_FIELD = 44.965

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.085, None),  # 1: stop
    (1.935, 0.22, (1.5445, 55.99)),
    (2.09, 0.046, None),
    (1.823, 0.408, (1.5445, 55.99)),
    (7.373, 0.187, None),  # 5
    (-5.151, 0.23, (1.6613, 20.37)),
    (-4.708, 0.305, None),
    (-3.332, 0.406, (1.5352, 56.09)),
    (-1.903, 0.179, None),
    (-0.768, 0.305, (1.6713, 19.24)),  # 10
    (-1.23, 0.03, None),
    (1.04, 0.87, (1.5352, 56.09)),
    (1.12, 0.999, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.801, -3.0985e-02, 1.4861e-01, -4.4429e-02, -1.1331e+00, -2.1831e-01, 8.2431e+00, -9.6444e+00),
    3: (4.7149, 5.3559e-02, 7.2738e-02, -6.1507e-01, -2.3609e-01, 1.8904e+00, 5.0121e+00, -1.541e+01),
    4: (-0.57931, 7.1823e-02, 3.4198e-02, -4.3151e-01, -2.9249e-01, 1.6414e+00, 3.2663e+00, -1.1793e+01),
    5: (-25.626, -1.1121e-01, -8.9677e-02, -4.7407e-01, 3.5603e-01, 4.5738e-01, -2.3575e+00, 4.6237e+00),
    6: (11.522, -1.4623e-01, -1.5575e-01, -1.2553e-01, -1.2418e-02, 1.6957e-01, 1.4951e+00, 1.8114e+00),
    7: (5.8747, -4.8754e-02, -6.74e-02, 3.2982e-02, 7.4524e-02, 3.2796e-02, 1.7623e-01, 2.3123e-01),
    8: (-3.7886, -1.2052e-01, 3.2843e-02, 1.236e-02, -2.774e-02, 7.8823e-04, 9.422e-02, -7.9858e-02),
    9: (1.3515, -1.26e-01, 5.3214e-02, 2.46e-02, 6.4834e-03, 9.0267e-03, 6.1917e-03, 3.499e-03),
    10: (-6.0956, -4.2669e-02, -1.3e-02, 5.4786e-03, -3.5489e-04, -5.1503e-03, -2.8014e-03, -7.7566e-04),
    11: (-5.2321, 4.401e-02, -1.8648e-02, -1.4185e-03, 3.462e-04, 2.1775e-04, 7.5074e-05, -1.7629e-05),
    12: (-7.5302, -7.4383e-02, 1.1186e-02, 1.3104e-04, -4.5706e-05, -5.1743e-06, -2.0455e-06, 3.2704e-07),
    13: (-4.8622, -3.9376e-02, 6.5036e-03, -9.5204e-04, 5.4992e-05, -3.2044e-07, -6.8827e-08, 5.2968e-09),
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
