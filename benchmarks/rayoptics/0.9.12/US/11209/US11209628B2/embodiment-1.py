"""US11209628B2/embodiment-1: miniature camera lens, 7 elements, 4.852 mm, f/1.55. RayOptics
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
EPD = 4.852 / 1.55
HALF_FIELD = 38.935

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.572, None),  # 1: stop
    (2.21, 0.851, (1.5462, 55.82)),
    (4.352, 0.04, None),
    (2.903, 0.313, (1.6667, 20.53)),
    (2.807, 0.549, None),  # 5
    (27.446, 0.302, (1.6667, 20.53)),
    (8.18, 0.068, None),
    (14.609, 0.583, (1.7198, 55.18)),
    (-11.164, 0.555, None),
    (5.123, 0.319, (1.6407, 23.82)),  # 10
    (2.827, 0.089, None),
    (2.215, 0.424, (1.5462, 55.82)),
    (5.961, 0.28, None),
    (3.416, 0.8, (1.7294, 38.19)),
    (1.75, 0.535, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.307, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.44206, -4.6111e-03, -2.4856e-03, -1.0083e-03, 8.4267e-04, -7.1235e-04, 1.9224e-04, -3.9774e-05),
    3: (-55.487, -4.842e-02, 3.7413e-02, -1.8271e-02, 5.6358e-03, -1.4922e-03, 3.0615e-04, -3.3631e-05),
    4: (0.9244, -1.1158e-01, 6.5777e-02, -2.9826e-02, 1.2027e-02, -4.5334e-03, 1.3462e-03, -1.466e-04),
    5: (2.8258, -1.6303e-02, -3.6951e-02, 7.5404e-02, -9.7185e-02, 7.4274e-02, -3.1663e-02, 5.6253e-03),
    6: (406.03, -5.0109e-02, 6.5791e-02, -1.6142e-01, 1.7891e-01, -1.158e-01, 3.856e-02, -4.7758e-03),
    7: (-146.38, -4.8291e-02, 1.0376e-01, -1.9686e-01, 1.8162e-01, -9.962e-02, 3.1685e-02, -4.2649e-03),
    8: (-275.41, -6.2401e-02, 9.3396e-02, -1.13e-01, 6.7566e-02, -1.8804e-02, 2.2581e-03, -7.3169e-05),
    9: (-21.513, -6.0819e-02, 3.792e-02, -3.1319e-02, 1.1235e-02, 7.5572e-04, -1.5105e-03, 2.7808e-04),
    10: (-208.38, -7.906e-03, -1.267e-02, 3.9225e-02, -4.2034e-02, 1.8808e-02, -3.9176e-03, 3.1386e-04),
    11: (-35.121, -1.0901e-01, 5.5424e-02, 1.5171e-02, -3.2568e-02, 1.4378e-02, -2.6897e-03, 1.8719e-04),
    12: (-11.441, 2.6583e-02, -1.0605e-01, 9.0068e-02, -4.1285e-02, 9.8136e-03, -1.158e-03, 5.5154e-05),
    13: (-258.38, 7.9837e-02, -1.2736e-01, 7.5804e-02, -2.5291e-02, 4.7339e-03, -4.5794e-04, 1.7799e-05),
    14: (-46.932, -1.5216e-01, 4.7212e-02, -4.9755e-03, -1.7989e-04, 8.6602e-05, -7.0842e-06, 1.8895e-07),
    15: (-7.619, -8.6215e-02, 3.4868e-02, -8.2801e-03, 1.1679e-03, -9.6836e-05, 4.3853e-06, -8.4198e-08),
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
