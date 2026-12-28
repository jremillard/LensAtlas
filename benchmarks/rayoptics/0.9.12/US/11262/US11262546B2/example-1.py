"""US11262546B2/example-1: miniature camera lens, 7 elements, 4.29 mm, f/1.68. RayOptics 0.9.12.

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
EPD = 4.29 / 1.68
HALF_FIELD = 39.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.57, None),  # 1: stop
    (1.7722, 0.7075, (1.544, 55.57)),
    (4.4891, 0.1507, None),
    (3.5194, 0.22, (1.671, 19.24)),
    (2.9991, 0.1452, None),  # 5
    (0.0, 0.1585, None),
    (17.9963, 0.4663, (1.544, 55.57)),
    (-3.3723, 0.0366, None),
    (-3.6699, 0.3141, (1.671, 19.24)),
    (-30.6966, 0.3371, None),  # 10
    (12.3026, 0.3297, (1.671, 19.24)),
    (2.5131, 0.0965, None),
    (2.5264, 0.502, (1.639, 23.52)),
    (-2.0546, 0.3514, None),
    (-2.4118, 0.3349, (1.607, 28.92)),  # 15
    (2.6446, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4227, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.6595094, 1.886365e-02, -9.818221e-05, 9.844447e-03, -7.149263e-03, 4.28971e-03, -8.970178e-04, 0.0),
    3: (11.49482, -7.19631e-02, 4.915023e-02, -6.505936e-02, 6.075169e-02, -3.382574e-02, 6.19515e-03, 0.0),
    4: (7.049543, -1.600507e-01, 4.213952e-02, 9.230484e-04, 2.037773e-02, -3.866724e-02, 1.469867e-02, 0.0),
    5: (-23.42974, -3.217768e-03, -4.041426e-02, 1.239636e-02, 1.269593e-01, -1.637783e-01, 6.363609e-02, 0.0),
    7: (-17.19363, -1.911947e-02, -4.515265e-02, 4.462317e-02, -8.508071e-02, 6.795477e-02, -3.740079e-02, 0.0),
    8: (6.229244, 2.048442e-01, -5.555174e-01, 8.004692e-01, -8.427267e-01, 5.076751e-01, -1.235538e-01, 0.0),
    9: (4.33419, 1.608275e-01, -5.693229e-01, 8.766533e-01, -9.40874e-01, 5.984788e-01, -1.635676e-01, 8.038193e-03),
    10: (0.0, -4.587295e-02, -1.081941e-02, -5.761718e-02, 1.031132e-01, -7.423358e-02, 2.320915e-02, -1.806116e-03),
    11: (-5.214826, -2.329669e-01, 2.715081e-01, -2.261598e-01, 2.19149e-02, 8.265038e-02, -5.042962e-02, 8.940907e-03),
    12: (-3.099051, -4.523061e-01, 4.412235e-01, -4.164109e-01, 2.509824e-01, -8.251939e-02, 1.391058e-02, -9.598113e-04),
    13: (0.5275, -1.814049e-01, 1.375461e-01, -1.36715e-01, 5.445127e-02, -9.048004e-03, 5.789819e-04, -1.375846e-05),
    14: (-16.50175, 3.929722e-03, 1.188054e-01, -1.377096e-01, 6.24084e-02, -1.418897e-02, 1.604373e-03, -7.121971e-05),
    15: (-26.54978, -2.48086e-01, 1.388689e-01, -3.198357e-02, 1.71268e-03, 6.011504e-04, -1.104875e-04, 5.609697e-06),
    16: (-4.53817, -1.880773e-01, 1.199882e-01, -5.182617e-02, 1.378677e-02, -2.162956e-03, 1.813461e-04, -6.214102e-06),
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
