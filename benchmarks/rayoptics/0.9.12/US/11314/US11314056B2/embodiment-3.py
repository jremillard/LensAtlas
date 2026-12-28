"""US11314056B2/embodiment-3: miniature camera lens, 6 elements, 2.802 mm, f/1.92. RayOptics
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
EPD = 2.802 / 1.92
HALF_FIELD = 43.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.163, None),  # 1: stop
    (1.57, 0.507, (1.5697, 37.71)),
    (2.313, 0.07, None),
    (2.327, 0.231, (1.6781, 19.39)),
    (2.234, 0.243, None),  # 5
    (8.568, 0.328, (1.5462, 55.95)),
    (8.452, 0.075, None),
    (6.212, 0.206, (1.6682, 20.4)),
    (10.518, 0.171, None),
    (10.741, 0.48, (1.5462, 55.95)),  # 10
    (-1.335, 0.553, None),
    (-7.634, 0.391, (1.5142, 56.26)),
    (1.355, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.164, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11731, -1.512904e-03, 3.6381152e-02, -1.30359758e-01, 2.88993021e-01, -3.25698303e-01, 2.36795864e-01, -6.8764897e-02),
    3: (-28.688, -1.56077517e-01, 4.27739098e-01, -5.84983256e-01, 2.32729893e-01, -8.7817147e-02, 1.88035462e-01, 1.28060837e-01),
    4: (-7.5378, -3.53932938e-01, 5.0505847e-01, -4.14498135e-01, 1.164386e-03, 8.8309477e-02, -1.90868216e-01, -1.49451416e-01),
    5: (-1.6578, -1.9419232e-01, 5.09007537e-01, -7.77740054e-01, 1.429443659e+00, -2.266230054e+00, 1.703709484e+00, -5.94997393e-01),
    6: (-24.213, -4.6744953e-02, -6.1245339e-02, 2.94432758e-01, -8.70670616e-01, 1.521584313e+00, -1.299621314e+00, 3.70211399e-01),
    7: (-37934000000000000.0, -2.26906704e-01, -2.33201296e-01, 1.194619854e+00, -2.438128515e+00, 2.440640555e+00, -1.118019538e+00, 2.34839422e-01),
    8: (-32050000000000000.0, -4.14908419e-01, 1.34506492e-01, 1.6148961e-01, 5.77182984e-01, -1.881748463e+00, 1.842243697e+00, -5.90713562e-01),
    9: (47.713, -3.05939777e-01, 2.3627872e-02, 3.42954417e-01, -4.10708812e-01, 1.83192779e-01, -3.5072125e-02, 5.349211e-03),
    10: (56.356, -1.4414814e-02, -1.24449957e-01, -6.4792015e-02, 3.21638486e-01, -3.38293659e-01, 1.43330832e-01, -2.0326596e-02),
    11: (-4.0061, -1.3725491e-02, -1.8058114e-02, -8.9319201e-02, 1.51219754e-01, -7.7891107e-02, 1.7245896e-02, -1.505865e-03),
    12: (14.422, -2.9571815e-01, 1.35135058e-01, 3.209606e-03, -1.5153607e-02, 4.15e-03, -4.64e-04, 2.02e-05),
    13: (-5.6132, -1.74624246e-01, 1.16747531e-01, -5.003699e-02, 1.3981848e-02, -2.44e-03, 2.37e-04, -9.67e-06),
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
