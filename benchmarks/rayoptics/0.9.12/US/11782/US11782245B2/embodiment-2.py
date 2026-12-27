"""US11782245B2/embodiment-2: miniature camera lens, 5 elements, 3.734 mm, f/1.65. RayOptics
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
EPD = 3.734 / 1.65
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.485, None),  # 1: stop
    (1.544, 0.682, (1.5831, 59.46)),
    (4.331, 0.121, None),
    (12.636, 0.22, (1.67, 19.39)),
    (5.185, 0.368, None),  # 5
    (-26.947, 0.406, (1.5444, 55.82)),
    (-18.124, 0.497, None),
    (173.456, 0.592, (1.5444, 55.82)),
    (-1.945, 0.416, None),
    (3.444, 0.32, (1.5438, 56.03)),  # 10
    (1.003, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.458, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.11945, -6.511e-03, 5.0076e-02, -2.0628e-01, 5.2881e-01, -8.3294e-01, 8.2698e-01, -5.1375e-01, 1.8687e-01, -3.1993e-02),
    3: (-36.599, -1.4982e-02, -6.6873e-02, 3.125e-01, -8.134e-01, 1.4072e+00, -1.5698e+00, 1.0474e+00, -3.7853e-01, 5.6826e-02),
    4: (79.79, -1.535e-01, 1.3848e-01, 1.2029e-01, -1.9373e-01, -2.2946e-01, 7.959e-01, -8.5702e-01, 4.3924e-01, -8.6579e-02),
    5: (16.257, -9.3949e-02, 1.3259e-01, 1.0929e-01, 1.9958e-02, -9.4022e-01, 1.8002e+00, -1.1909e+00, -6.0132e-02, 3.0017e-01),
    6: (-98.978, -1.9464e-01, 1.9099e-01, -1.1836e+00, 3.9377e+00, -8.0755e+00, 9.3788e+00, -5.3461e+00, 5.3442e-01, 5.1735e-01),
    7: (-23.567, -1.2892e-01, -1.0355e-01, 5.4303e-01, -1.8634e+00, 3.758e+00, -4.7009e+00, 3.5917e+00, -1.5465e+00, 2.9093e-01),
    8: (-49.524, -1.8781e-02, -5.4631e-02, 3.6393e-02, -1.5257e-03, -4.5421e-02, 4.4678e-02, -1.9861e-02, 4.3813e-03, -3.531e-04),
    9: (-2.2542, -6.0045e-02, 1.2064e-01, -2.4205e-01, 3.2667e-01, -2.7577e-01, 1.3969e-01, -4.0848e-02, 6.3414e-03, -4.0437e-04),
    10: (-149.56, -5.2793e-01, 4.6935e-01, -2.5469e-01, 9.36e-02, -2.2966e-02, 3.6667e-03, -3.6407e-04, 2.0339e-05, -4.8609e-07),
    11: (-7.9843, -2.1485e-01, 1.6731e-01, -8.5977e-02, 2.9225e-02, -6.565e-03, 9.3348e-04, -7.7768e-05, 3.2763e-06, -4.7252e-08),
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
