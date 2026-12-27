"""US11262546B2/example-5: miniature camera lens, 7 elements, 4.1 mm, f/1.71. RayOptics 0.9.12.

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
EPD = 4.1 / 1.71
HALF_FIELD = 38.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.5, None),  # 1: stop
    (1.7009, 0.8198, (1.544, 55.57)),
    (3.8099, 0.0651, None),
    (3.2848, 0.2232, (1.671, 19.24)),
    (3.3175, 0.191, None),  # 5
    (0.0, 0.1612, None),
    (1343.975, 0.4235, (1.544, 55.57)),
    (-2.777, 0.0421, None),
    (-3.468, 0.2578, (1.661, 20.37)),
    (727.0879, 0.2731, None),  # 10
    (6.7233, 0.3058, (1.661, 20.37)),
    (2.0838, 0.1138, None),
    (2.2381, 0.4806, (1.64, 23.53)),
    (-2.6065, 0.3656, None),
    (-2.4403, 0.3924, (1.584, 30.1)),  # 15
    (2.7894, 0.372, None),
    (0.0, 0.1953, (1.517, 64.2)),
    (0.0, 0.288, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.7925997, 2.474445e-02, -4.685074e-03, 1.150193e-02, -1.269658e-02, 1.048073e-02, -4.119798e-03, 0.0),
    3: (8.025059, -1.41696e-01, 8.131421e-02, -1.027187e-01, 1.153581e-01, -7.619726e-02, 1.718689e-02, 0.0),
    4: (6.600002, -1.650681e-01, 3.418661e-02, 1.287678e-02, 5.69939e-02, -8.267767e-02, 2.759003e-02, 0.0),
    5: (-12.30211, 1.171603e-02, -3.296574e-02, 1.326687e-02, 2.432695e-01, -3.429758e-01, 1.497193e-01, 0.0),
    7: (0.0, -3.283357e-02, 5.770227e-03, 2.478468e-02, -1.753389e-01, 1.869151e-01, -8.235755e-02, 0.0),
    8: (4.483226, 2.938086e-01, -7.41388e-01, 1.312262e+00, -1.660207e+00, 1.127734e+00, -2.987608e-01, 0.0),
    9: (-2.038091, 2.374934e-01, -8.325261e-01, 1.459255e+00, -1.827336e+00, 1.315645e+00, -4.209083e-01, 3.335798e-02),
    10: (0.0, -3.856639e-02, -3.407242e-02, -9.756804e-02, 2.100908e-01, -1.624409e-01, 5.610982e-02, -6.303629e-03),
    11: (2.112709, -3.341502e-01, 4.242819e-01, -3.810218e-01, 3.493625e-02, 1.892661e-01, -1.23408e-01, 2.33786e-02),
    12: (-1.671019, -5.741281e-01, 6.223601e-01, -6.857533e-01, 4.825763e-01, -1.838069e-01, 3.573043e-02, -2.845575e-03),
    13: (0.3876869, -1.946107e-01, 1.811665e-01, -2.258442e-01, 1.047321e-01, -2.00502e-02, 1.467285e-03, -3.881386e-05),
    14: (-19.73596, 1.610352e-02, 1.692566e-01, -2.297601e-01, 1.200454e-01, -3.147722e-02, 4.120544e-03, -2.135062e-04),
    15: (-16.42796, -2.838652e-01, 1.954684e-01, -5.366523e-02, 3.299746e-03, 1.356742e-03, -2.792729e-04, 1.570742e-05),
    16: (-0.9895395, -2.389077e-01, 1.722407e-01, -8.690469e-02, 2.683961e-02, -4.82446e-03, 4.591835e-04, -1.778641e-05),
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
