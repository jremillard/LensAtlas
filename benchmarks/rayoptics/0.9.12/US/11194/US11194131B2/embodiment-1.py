"""US11194131B2/embodiment-1: miniature camera lens, 7 elements, 4.386 mm, f/1.66. RayOptics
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
EPD = 4.386 / 1.66
HALF_FIELD = 37.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.382, None),  # 1: stop
    (2.015, 0.601, (1.5441, 55.93)),
    (4.164, 0.161, None),
    (4.534, 0.418, (1.5441, 55.93)),
    (-198.42, 0.025, None),  # 5
    (4.669, 0.228, (1.6713, 19.24)),
    (2.654, 0.462, None),
    (20.371, 0.478, (1.5441, 55.93)),
    (39.331, 0.103, None),
    (-4.443, 0.333, (1.7174, 29.62)),  # 10
    (-4.445, 0.157, None),
    (2.192, 0.532, (1.5441, 55.93)),
    (4.162, 0.592, None),
    (-20.286, 0.689, (1.7174, 29.62)),
    (3.427, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.211, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.068178, -7.1462e-03, -7.2264e-03, 6.1334e-03, -6.5541e-03, 1.4054e-03, 0.0, 0.0),
    3: (-14.899, -2.9525e-02, -1.031e-02, 7.0167e-03, 0.0, 0.0, 0.0, 0.0),
    4: (-7.8809, -5.4962e-02, -1.8053e-02, 3.6336e-02, -1.0096e-02, 0.0, 0.0, 0.0),
    5: (-10.0, -4.9215e-02, 1.6473e-02, -4.8998e-03, -7.773e-04, 0.0, 0.0, 0.0),
    6: (-0.035162, -6.2431e-02, 4.4816e-02, -6.5884e-02, 4.1996e-02, -7.8264e-03, 0.0, 0.0),
    7: (2.7756, -6.3488e-02, 1.9265e-02, -3.6151e-02, 1.9971e-02, -1.3852e-03, 0.0, 0.0),
    8: (10.0, -5.0629e-02, 1.311e-02, -4.1495e-02, 5.4634e-02, -5.4013e-02, 1.8706e-02, 0.0),
    9: (-50.0, 6.7043e-03, -1.2631e-01, 7.678e-02, -2.5515e-02, 3.1454e-03, 3.4263e-04, 0.0),
    10: (4.2422, 7.3806e-02, -1.4635e-01, 2.2287e-02, 1.1704e-01, -9.3236e-02, 2.8546e-02, -3.3128e-03),
    11: (-8.4124, -5.4532e-02, -2.888e-02, 1.4572e-02, 3.5297e-02, -2.4808e-02, 5.7853e-03, -4.5926e-04),
    12: (-0.27262, -7.3722e-02, -2.4331e-02, 1.975e-02, -9.8091e-03, 2.2788e-03, -1.8166e-04, 0.0),
    13: (-1.1377, 5.1582e-02, -7.3778e-02, 3.4769e-02, -1.0404e-02, 1.9617e-03, -2.1103e-04, 9.745e-06),
    14: (-10.0, -9.0165e-02, 1.9631e-02, 2.7293e-03, -1.8419e-03, 3.2706e-04, -2.6136e-05, 8.0231e-07),
    15: (-0.42966, -9.2729e-02, 2.62e-02, -6.9505e-03, 1.3126e-03, -1.4836e-04, 8.9427e-06, -2.2205e-07),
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
