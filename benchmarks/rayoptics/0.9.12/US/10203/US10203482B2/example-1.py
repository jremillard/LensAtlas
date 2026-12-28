"""US10203482B2/example-1: miniature camera lens, 6 elements, 3.86 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 3.86 / 2.24
HALF_FIELD = 38.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.255, None),  # 1: stop
    (1.441, 0.555, (1.5443, 55.86)),
    (5.904, 0.055, None),
    (5.47, 0.223, (1.6391, 23.25)),
    (2.486, 0.248, None),  # 5
    (4.087, 0.363, (1.5348, 55.66)),
    (10.337, 0.366, None),
    (-8.933, 0.32, (1.6391, 23.25)),
    (-165.069, 0.163, None),
    (11.888, 0.5, (1.5348, 55.66)),  # 10
    (-1.406, 0.05, None),
    (-19.374, 0.55, (1.5348, 55.66)),
    (1.094, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.599, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -8.069e-03, 4.412e-02, -1.862e-01, 2.877e-01, -1.942e-01, 0.0, 0.0),
    3: (0.0, -3.191e-01, 7.599e-01, -8.703e-01, 3.098e-01, 0.0, 0.0, 0.0),
    4: (0.0, -4.654e-01, 1.308e+00, -1.556e+00, 7.29e-01, -4.038e-02, 0.0, 0.0),
    5: (0.0, -2.766e-01, 8.96e-01, -1.115e+00, 7.933e-01, -2.012e-01, 0.0, 0.0),
    6: (0.0, -2.188e-01, 2.427e-01, -3.744e-01, 4.795e-01, -1.951e-01, 0.0, 0.0),
    7: (0.0, -1.067e-01, -6.075e-02, 1.274e-01, -1.108e-01, 7.6e-02, 0.0, 0.0),
    8: (0.0, -8.926e-02, 2.208e-02, -2.656e-02, -3.513e-02, 6.935e-02, -3.457e-02, 0.0),
    9: (0.0, -1.969e-01, 2.461e-01, -4.107e-01, 4.723e-01, -2.971e-01, 9.502e-02, -1.227e-02),
    10: (0.0, 1.147e-03, -2.455e-02, -2.126e-02, 7.463e-03, 0.0, 0.0, 0.0),
    11: (-10.05, 9.956e-02, -2.506e-02, -1.478e-02, -6.263e-03, 1.068e-02, -3.459e-03, 3.508e-04),
    12: (0.0, -1.444e-01, 3.814e-02, 2.196e-02, -1.33e-02, 2.524e-03, -1.657e-04, -2.513e-07),
    13: (-7.747, -1.173e-01, 6.785e-02, -3.201e-02, 9.913e-03, -1.869e-03, 1.918e-04, -8.111e-06),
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
