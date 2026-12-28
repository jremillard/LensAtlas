"""US11287613B2/embodiment-1: miniature camera lens, 6 elements, 4.582 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 4.582 / 2.4
HALF_FIELD = 34.895

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.823, 0.682, (1.5439, 55.95)),
    (1.721, 0.05, None),
    (1.559, 0.497, (1.5439, 55.95)),
    (4.678, 0.289, None),  # 5
    (34.918, 0.47, (1.5439, 55.95)),
    (-3.676, 0.171, None),
    (-2.187, 0.49, (1.6713, 19.24)),
    (-4.764, 0.148, None),
    (-9.362, 1.163, (1.6713, 19.24)),  # 10
    (-3.563, 0.202, None),
    (19.136, 0.659, (1.6397, 23.53)),
    (1.771, 0.3, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.383, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.662, -4.4904e-02, -2.5378e-02, 3.4408e-03, -2.9677e-02, -1.8814e-02, 5.2478e-02, -3.6486e-02, 0.0, 0.0),
    3: (0.0, -1.7676e-01, 5.0335e-02, -1.0284e-01, 4.3084e-02, -5.0896e-03, -3.0291e-05, -5.7815e-05, 0.0, 0.0),
    4: (0.0, -1.6878e-01, 4.396e-02, -1.2603e-01, 9.7652e-02, -4.9601e-02, 1.376e-07, 5.2249e-08, 0.0, 0.0),
    5: (0.0, -3.9555e-02, 2.7822e-02, -1.4577e-01, 2.7233e-01, -1.6972e-01, -2.4982e-06, -4.0094e-10, 0.0, 0.0),
    6: (0.0, -1.0289e-01, 3.9295e-02, -8.0669e-02, 1.5521e-01, 4.3602e-02, -1.1538e-01, -7.6325e-11, 0.0, 0.0),
    7: (4.0648, -1.0014e-01, -2.2346e-01, 7.9806e-01, -1.2606e+00, 1.077e+00, -3.9649e-01, -3.4894e-07, 0.0, 0.0),
    8: (2.1042, 2.1423e-02, -5.078e-01, 1.352e+00, -1.8429e+00, 1.2279e+00, -3.5154e-01, 3.0283e-08, 0.0, 0.0),
    9: (0.0, 1.8993e-01, -6.7989e-01, 9.8064e-01, -7.4649e-01, 2.2717e-01, 1.3794e-02, -1.5108e-02, 0.0, 0.0),
    10: (0.0, 1.6905e-01, -5.3197e-01, 5.9655e-01, -3.6297e-01, 6.4489e-04, 2.5613e-01, -2.8923e-01, 1.4682e-01, -2.862e-02),
    11: (1.0667, 6.3009e-02, -1.4721e-01, 1.1259e-01, -6.195e-02, 2.8526e-02, -9.3524e-03, 1.9261e-03, -2.3029e-04, 1.2906e-05),
    12: (41.239, -1.2861e-01, -8.2085e-02, 1.4563e-01, -1.2701e-01, 7.484e-02, -2.7451e-02, 5.8877e-03, -6.7512e-04, 3.1994e-05),
    13: (-1.3243, -2.0028e-01, 1.0421e-01, -4.0279e-02, 1.1222e-02, -2.2328e-03, 3.1306e-04, -2.9638e-05, 1.6951e-06, -4.3661e-08),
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
