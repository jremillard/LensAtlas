"""US11209616B1/embodiment-1: miniature camera lens, 6 elements, 5.478 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.478 / 1.9
HALF_FIELD = 38.725

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.598, None),  # 1: stop
    (1.989, 0.841, (1.5444, 55.82)),
    (8.244, 0.107, None),
    (5.316, 0.25, (1.67, 19.39)),
    (3.086, 0.41, None),  # 5
    (19.832, 0.4, (1.5661, 37.71)),
    (14.894, 0.164, None),
    (13.339, 0.404, (1.5844, 28.22)),
    (17.639, 0.372, None),
    (15.457, 1.372, (1.5444, 55.82)),  # 10
    (-3.194, 0.578, None),
    (-4.647, 0.6, (1.5346, 55.69)),
    (2.907, 0.46, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.328, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.79607, 5.9806e-03, 5.0227e-02, -1.2839e-01, 1.9625e-01, -1.8146e-01, 1.0443e-01, -3.6839e-02, 7.372e-03, -6.4998e-04),
    3: (0.0, -6.6288e-02, 1.4186e-01, -2.8043e-01, 4.3509e-01, -4.6343e-01, 3.2342e-01, -1.4134e-01, 3.5124e-02, -3.7986e-03),
    4: (0.0, -1.0952e-01, 2.3976e-01, -5.0567e-01, 9.2398e-01, -1.1555e+00, 9.2994e-01, -4.6047e-01, 1.2781e-01, -1.5264e-02),
    5: (0.0, -5.1956e-02, 1.3775e-01, -3.049e-01, 6.7327e-01, -9.6023e-01, 8.5891e-01, -4.7119e-01, 1.4873e-01, -2.0975e-02),
    6: (0.0, -6.235e-02, 1.0738e-01, -3.0815e-01, 5.8928e-01, -7.4294e-01, 5.976e-01, -2.877e-01, 7.4031e-02, -7.384e-03),
    7: (0.0, -1.0762e-01, 1.6754e-01, -3.3639e-01, 4.6294e-01, -4.2073e-01, 2.445e-01, -8.3299e-02, 1.4217e-02, -8.033e-04),
    8: (0.0, -1.0624e-01, 4.4522e-02, 3.7187e-02, -1.0989e-01, 1.1702e-01, -6.3858e-02, 1.8444e-02, -2.5477e-03, 1.087e-04),
    9: (0.0, -7.8564e-02, 2.083e-02, 2.9195e-02, -4.7321e-02, 3.824e-02, -1.7583e-02, 4.5781e-03, -6.3044e-04, 3.5622e-05),
    10: (0.0, -2.9248e-02, 8.5525e-04, 5.7511e-03, -4.6626e-03, 2.3736e-03, -7.3973e-04, 1.3432e-04, -1.3148e-05, 5.3907e-07),
    11: (0.0, 1.3794e-02, -6.5729e-03, -4.1094e-04, 2.5953e-03, -1.5012e-03, 4.1855e-04, -6.2754e-05, 4.86e-06, -1.5278e-07),
    12: (-1.0, -8.1629e-02, 3.3395e-02, -1.665e-02, 8.1847e-03, -2.8071e-03, 5.8253e-04, -6.9171e-05, 4.3368e-06, -1.1172e-07),
    13: (-13.341, -3.7656e-02, 1.1669e-02, -2.8904e-03, 5.4192e-04, -7.5735e-05, 7.3322e-06, -4.5329e-07, 1.5958e-08, -2.4237e-10),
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
