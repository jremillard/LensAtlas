"""US10534160B2/embodiment-3: miniature camera lens, 6 elements, 4.206 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.206 / 2.2
HALF_FIELD = 42.625

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.905, 0.687, (1.5439, 55.95)),
    (5.463, 0.072, None),
    (5.409, 0.243, (2.1019, 16.79)),
    (3.61, 0.304, None),  # 5
    (-45.865, 0.579, (1.5439, 55.95)),
    (-4.296, 0.306, None),
    (-4.41, 0.167, (1.6355, 23.97)),
    (-6.857, 0.266, None),
    (2.959, 0.426, (1.713, 53.87)),  # 10
    (-41.658, 0.791, None),
    (-1.37, 0.2, (1.5352, 56.12)),
    (-9.017, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.541, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.14509, 7.8791e-03, -6.9577e-03, -7.8073e-04, 1.2129e-02, -9.3329e-03, 4.0385e-03, -2.1152e-03),
    3: (18.401, -1.4047e-01, 1.2083e-01, -2.6141e-02, -3.1095e-02, 1.4784e-02, 1.4707e-02, 2.7979e-04),
    4: (22.057, -1.4221e-01, 1.5095e-01, -6.3067e-02, -1.9873e-02, 1.4635e-02, 1.3463e-02, -7.8954e-03),
    5: (4.6525, -6.521e-02, 9.4073e-02, -2.675e-02, 8.875e-03, -4.0819e-02, 3.8665e-02, -8.3087e-03),
    6: (0.0, -7.2313e-02, 1.9564e-03, 1.1052e-03, -1.4803e-02, 2.4678e-02, -2.3595e-02, 1.4223e-02),
    7: (2.7047, -7.7055e-02, -1.6546e-02, 4.0035e-03, 1.2133e-03, -1.1949e-02, 9.759e-03, -2.2882e-03),
    8: (-62.403, -1.2295e-01, 7.0716e-02, -1.404e-02, -8.95e-05, 2.4939e-03, -1.277e-03, 1.7418e-04),
    9: (-0.84957, -1.2493e-01, 6.0387e-02, -9.4923e-04, -2.1512e-03, -3.4343e-04, 1.1524e-04, 4.2929e-06),
    10: (-0.80196, -5.9028e-02, -6.1532e-04, -4.3211e-04, -9.3462e-04, 5.8464e-04, -1.9039e-04, 2.4038e-05),
    11: (-22817.0, 3.2236e-02, -3.196e-02, 9.0163e-03, -1.5434e-03, 1.7967e-04, -1.5653e-05, 8.5573e-07),
    12: (-1.6666, 2.1588e-02, -1.571e-02, 5.8206e-03, -9.891e-04, 9.0031e-05, -4.1529e-06, 1.0974e-07),
    13: (-356.99, 5.767e-03, -8.3679e-03, 2.6443e-03, -5.1185e-04, 5.2747e-05, -2.6578e-06, 5.8374e-08),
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
