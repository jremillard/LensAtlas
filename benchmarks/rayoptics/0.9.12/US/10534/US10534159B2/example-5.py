"""US10534159B2/example-5: miniature camera lens, 5 elements, 3.99 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.99 / 2.2
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2786, None),  # 1: stop
    (1.3891, 0.5917, (1.544, 55.86)),
    (10.3138, 0.0518, None),
    (-47.4168, 0.21, (1.65, 21.54)),
    (5.0412, 0.3507, None),  # 5
    (9.2925, 0.2571, (1.65, 21.54)),
    (13.553, 0.258, None),
    (-2.2371, 0.4657, (1.535, 55.66)),
    (-1.7203, 0.111, None),
    (0.0, 0.3339, (1.65, 21.54)),  # 10
    (0.0, 0.1951, None),
    (2.7535, 0.5674, (1.535, 55.66)),
    (1.326, 0.5, None),
    (0.0, 0.21, (1.535, 55.66)),
    (0.0, 0.5006, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.001967214, -1.230843e-02, 5.31638e-02, -2.070441e-01, 2.846545e-01, -2.062404e-01, 0.0, 0.0),
    3: (0.0, -1.492996e-01, 1.755109e-01, 5.469286e-02, -4.001771e-01, 1.660656e-01, 4.97833e-02, 0.0),
    4: (0.0, -1.096284e-01, 4.521449e-01, -3.273939e-01, -2.444808e-02, 7.72721e-02, 6.390219e-02, 0.0),
    5: (9.185831, -2.076675e-02, 5.239162e-01, -1.172253e+00, 2.191852e+00, -2.343305e+00, 1.260009e+00, 0.0),
    6: (-22.61108, -2.74972e-01, 5.317845e-01, -2.772007e+00, 7.686206e+00, -1.253627e+01, 1.086791e+01, -3.610737e+00),
    7: (0.0, -2.349594e-01, 4.24061e-01, -1.63007e+00, 3.513204e+00, -4.552804e+00, 3.247415e+00, -9.116352e-01),
    8: (1.346033, -7.577301e-02, 3.26788e-01, -4.33079e-01, 3.252284e-01, -8.808337e-02, 3.468094e-03, -6.150255e-03),
    9: (0.2810815, -1.05817e-01, 2.522699e-01, -3.581994e-01, 4.200004e-01, -2.346092e-01, 5.572865e-02, -4.097313e-03),
    10: (0.0, 9.006051e-02, -2.875964e-01, 1.7585e-01, -4.801363e-02, 6.79791e-04, 2.491055e-03, -2.915291e-04),
    11: (0.0, 1.212194e-01, -2.831611e-01, 1.998812e-01, -7.60661e-02, 1.685584e-02, -2.094392e-03, 1.170872e-04),
    12: (-0.3290207, -3.832958e-01, 2.009147e-01, -5.709034e-02, 9.985621e-03, -1.08504e-03, 6.795963e-05, -1.944248e-06),
    13: (-6.502101, -1.596048e-01, 7.691617e-02, -2.363937e-02, 4.445327e-03, -5.427541e-04, 4.440794e-05, -1.850052e-06),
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
