"""US11249286B2/embodiment-3: miniature camera lens, 6 elements, 3.549 mm, f/2.78. RayOptics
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
EPD = 3.549 / 2.78
HALF_FIELD = 41.945

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.467, 0.491, (1.5439, 55.95)),
    (8.194, 0.136, None),
    (-35.333, 0.371, (1.5439, 55.95)),
    (-9.59, 0.202, None),  # 5
    (-2.476, 0.36, (1.5672, 37.49)),
    (-1.08, 0.098, None),
    (-1.364, 0.329, (1.6713, 19.24)),
    (16.5, 0.142, None),
    (6.303, 0.762, (1.6713, 19.24)),  # 10
    (-3.121, 0.196, None),
    (10.617, 0.576, (1.5843, 28.25)),
    (1.352, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.291, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.82892, -5.8991e-02, 1.4675e-01, -9.1017e-01, 1.3125e+00, -2.6861e-01, 3.2895e-01, -1.5177e+00, 0.0, 0.0),
    3: (0.0, -8.1039e-02, 4.8329e-02, -1.1055e+00, 1.7232e+00, 4.6492e-02, 6.414e-01, 3.5226e-04, 0.0, 0.0),
    4: (0.0, -1.0878e-01, 4.6971e-02, -1.3853e+00, 1.9933e+00, 8.6927e-01, -2.9769e-01, 8.0634e-04, 0.0, 0.0),
    5: (0.0, -6.3599e-02, -1.9989e-01, 2.552e-01, -8.6277e-01, -4.1705e-01, 1.5211e-01, 1.8431e+00, 0.0, 0.0),
    6: (2.8026, -1.1715e-01, 9.7657e-02, -2.0438e-01, -9.3022e-02, -4.5343e-01, -8.5642e-01, -5.1595e-01, 0.0, 0.0),
    7: (-4.2501, -1.5677e-01, -2.6782e-02, 2.3452e-02, 3.707e-02, -1.5132e-01, -1.1625e-01, 7.3321e-02, 0.0, 0.0),
    8: (-7.0929, -1.658e-01, 3.5632e-02, -7.091e-01, 1.0835e+00, -1.4466e+00, 1.2414e+00, -3.1777e-01, 0.0, 0.0),
    9: (0.0, -1.9342e-01, 3.9533e-01, -1.2588e+00, 1.9119e+00, -1.7289e+00, 8.594e-01, -1.6838e-01, 0.0, 0.0),
    10: (0.0, -7.0202e-02, 1.6312e-01, -5.4833e-01, 7.3899e-01, -5.8818e-01, 2.4354e-01, -3.8691e-02, 0.0, 0.0),
    11: (-5.9385, 1.3757e-01, -2.3649e-01, 2.0112e-01, -9.6446e-02, 2.6164e-02, -3.7163e-03, 2.1277e-04, 0.0, 0.0),
    12: (15.573, -1.107e-01, -2.0713e-01, 2.7675e-01, -1.4731e-01, 4.3538e-02, -7.5472e-03, 7.3403e-04, -3.3557e-05, 3.5127e-07),
    13: (-2.9401, -2.0222e-01, 1.2314e-01, -5.9265e-02, 2.2818e-02, -6.6179e-03, 1.3063e-03, -1.6028e-04, 1.0862e-05, -3.0717e-07),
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
