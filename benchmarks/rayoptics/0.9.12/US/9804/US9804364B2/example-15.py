"""US9804364B2/example-15: miniature camera lens, 6 elements, 3.407 mm, f/2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.407 / 2.13
HALF_FIELD = 40.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.622, 0.332, (1.5348, 55.66)),  # 1
    (-7.538, 0.025, None),
    (0.0, 0.06, None),  # 3: stop
    (6.029, 0.513, (1.5348, 55.66)),
    (-10.935, 0.278, None),  # 5
    (-3.418, 0.22, (1.6349, 23.97)),
    (16.109, 0.115, None),
    (3.871, 0.485, (1.5348, 55.66)),
    (-10.847, 0.396, None),
    (-2.31, 0.509, (1.6142, 25.58)),  # 10
    (-1.093, 0.03, None),
    (10.232, 0.839, (1.6142, 25.58)),
    (1.103, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.502, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -7.515e-02, 5.369e-03, -9.424e-03, 7.979e-02, -4.129e-02, -2.026e-03, 0.0),
    2: (0.0, -2.447e-03, 2.031e-02, 6.836e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 4.193e-02, 3.248e-02, -7.829e-03, 0.0, 0.0, 0.0, 0.0),
    5: (20.43, -1.5e-01, -2.249e-02, 1.238e-01, -1.354e-01, 5.327e-02, 5.284e-03, -7.114e-03),
    6: (3.536, -2.737e-01, 3.051e-01, 5.906e-02, -2.347e-01, 3.294e-02, 2.736e-02, 1.037e-03),
    7: (0.0, -2.254e-01, 2.713e-01, 3.135e-02, -2.077e-01, 1.298e-01, -5.105e-02, 1.073e-02),
    8: (0.0, -4.894e-02, -7.72e-02, 1.597e-01, -1.771e-01, 6.607e-02, 3.202e-02, -2.24e-02),
    9: (-91.89, 9.285e-03, -6.617e-03, -2.617e-02, 5.633e-05, -4.387e-03, 5.02e-03, -1.607e-03),
    10: (1.692, 5.375e-02, -7.348e-02, 2.851e-02, -3.155e-03, -6.132e-03, 4.392e-03, -3.282e-03),
    11: (-0.4947, 1.456e-01, -1.449e-01, 1.141e-01, -5.496e-02, 1.502e-02, -5.338e-04, 4.992e-04),
    12: (15.58, -2.032e-01, 4.289e-02, -7.925e-03, 1.116e-02, -5.48e-03, 1.049e-04, 2.505e-04),
    13: (-5.34, -8.327e-02, 3.605e-02, -1.285e-02, 3.19e-03, -5.268e-04, 4.953e-05, -1.999e-06),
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
