"""US10495853B2/embodiment-1: miniature camera lens, 6 elements, 4.217 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.217 / 2.2
HALF_FIELD = 42.415

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (1.946, 0.5, (1.5891, 61.25)),
    (26.466, 0.04, None),
    (7.66, 0.23, (1.6613, 20.37)),
    (3.563, 0.387, None),  # 5
    (-4.875, 0.23, (1.6713, 19.24)),
    (-9.122, 0.192, None),
    (82.332, 0.592, (1.5352, 56.09)),
    (-56.338, 0.41, None),
    (10.367, 0.598, (1.5352, 56.09)),  # 10
    (-1.956, 0.829, None),
    (-2.098, 0.32, (1.713, 53.87)),
    (7.469, 0.165, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.6467e-03, 5.3541e-03, -1.6664e-02, 8.5267e-03, 5.9579e-03, -6.0779e-03, 0.0),
    3: (0.0, 3.1078e-02, -2.8322e-02, 9.8118e-03, 7.5866e-03, 5.861e-03, -5.1006e-03, -2.9706e-03),
    4: (22.497, 8.2462e-03, -1.8086e-02, 1.1159e-02, 1.1947e-02, 2.8529e-04, -1.4969e-03, -2.119e-03),
    5: (0.0, -3.1768e-02, -7.9065e-03, -9.9911e-03, -6.4399e-03, 1.6172e-03, 3.8761e-03, 1.9704e-04),
    6: (15.67, -8.0491e-02, 2.1485e-02, 1.1435e-02, -1.142e-02, -2.0584e-03, 4.9905e-03, 3.7903e-03),
    7: (36.506, -7.7704e-02, 7.1507e-02, 1.3047e-02, 3.614e-03, 4.7656e-03, -8.7867e-03, 2.4118e-03),
    8: (0.0, -1.102e-01, 4.7173e-02, -1.4967e-03, -8.3232e-04, 5.1943e-04, -3.7298e-04, 8.5431e-05),
    9: (0.0, -1.0258e-01, 4.9363e-03, -2.5994e-03, 2.3612e-03, -9.1396e-04, -5.2916e-05, 1.5911e-04),
    10: (0.0, -3.5542e-02, 3.2165e-03, -3.5059e-03, 7.3204e-04, -4.0729e-05, -1.9301e-05, 5.1153e-06),
    11: (-0.46902, 4.8351e-02, 3.0695e-03, -1.8743e-03, 2.5632e-04, -5.1902e-06, -8.9712e-07, 1.7825e-08),
    12: (-5.6583, -3.422e-02, 7.047e-03, 6.1035e-05, -6.6649e-05, -5.0601e-06, 1.4683e-06, -7.1196e-08),
    13: (3.7026, -3.1843e-02, 3.5058e-03, -2.3169e-04, 7.9324e-06, -4.7609e-06, 8.1238e-07, -3.7319e-08),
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
