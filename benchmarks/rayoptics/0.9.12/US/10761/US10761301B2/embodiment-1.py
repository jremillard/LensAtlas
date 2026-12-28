"""US10761301B2/embodiment-1: miniature camera lens, 6 elements, 3.521 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.521 / 2
HALF_FIELD = 39.615

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (2.104, 0.215, (1.671, 19.243)),
    (1.429, 0.035, None),
    (1.525, 0.548, (1.713, 53.867)),
    (10.392, 0.228, None),  # 5
    (4.553, 0.221, (1.661, 20.373)),
    (4.678, 0.264, None),
    (-4.263, 0.563, (1.713, 53.867)),
    (-2.386, 0.313, None),
    (-1.048, 0.326, (1.671, 19.243)),  # 10
    (-1.315, 0.035, None),
    (2.326, 0.866, (1.535, 56.093)),
    (1.411, 0.777, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6752, -1.4411e-01, 6.165e-02, -2.3118e-02, -6.5468e-02, 2.5746e-02, 9.5124e-02, -6.7316e-02),
    3: (-6.0121, -1.3767e-01, 1.6889e-01, -7.6993e-02, -2.3712e-01, 1.1744e-01, 3.0937e-01, -2.4091e-01),
    4: (0.62163, -1.9026e-01, 2.6198e-01, -1.4762e-01, -1.8111e-01, 8.6428e-02, 2.5461e-01, -2.3071e-01),
    5: (-37.628, -3.9568e-02, 4.0297e-02, 1.8083e-02, -7.3085e-02, -1.6542e-02, -8.9343e-02, 7.7735e-02),
    6: (10.506, -1.7479e-01, -1.1688e-02, 1.8583e-02, 4.5151e-02, -1.5963e-01, -1.4043e-01, 2.6174e-01),
    7: (-2.9993, -1.2604e-01, -2.5723e-04, 3.0703e-02, 2.466e-02, -4.8929e-02, -6.5962e-02, 1.3682e-01),
    8: (0.0, -1.1972e-01, 6.6044e-03, 2.1206e-03, -3.5565e-03, 2.2889e-02, 1.5808e-02, -2.0957e-02),
    9: (2.0032, -8.096e-02, 3.9754e-02, 1.4158e-02, -4.6108e-03, 1.0854e-04, 4.4126e-03, -2.4412e-04),
    10: (-4.7197, -6.0436e-02, 1.833e-02, -1.2358e-02, -4.3771e-03, 5.7559e-04, 2.0244e-04, -1.4587e-04),
    11: (-4.0323, 4.1856e-02, -2.9576e-02, 3.0228e-03, 1.3864e-03, 3.2645e-04, 3.2531e-05, -1.0193e-04),
    12: (-16.515, -1.1485e-01, 2.1412e-02, -1.0236e-04, -5.0466e-05, -3.8311e-06, -1.159e-05, -3.0879e-07),
    13: (-6.721, -4.9884e-02, 1.0905e-02, -1.9823e-03, 1.6244e-04, -4.8553e-06, -3.3965e-07, 3.7078e-08),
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
