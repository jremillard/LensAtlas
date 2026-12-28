"""US11204485B2/embodiment-3: miniature camera lens, 6 elements, 3.966 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.966 / 2
HALF_FIELD = 37.655

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.284, None),  # 1: stop
    (1.834, 0.54, (1.5462, 55.95)),
    (1.87, 0.103, None),
    (1.741, 0.258, (1.669, 20.41)),
    (1.618, 0.196, None),  # 5
    (3.993, 0.462, (1.5462, 55.95)),
    (3.682, 0.025, None),
    (3.297, 0.39, (1.5461, 56.03)),
    (-72.895, 0.449, None),
    (3.047, 0.758, (1.5462, 55.95)),  # 10
    (-26.386, 0.67, None),
    (8.544, 0.575, (1.5461, 56.03)),
    (1.749, 0.389, None),
    (0.0, 0.21, (1.5187, 64.17)),
    (0.0, 0.305, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.72311, -2.4136e-02, 1.1349e-02, -4.9336e-02, 9.2822e-02, -8.0464e-02, 2.7977e-02, 1.1769e-03),
    3: (-15.682, -4.2303e-02, 8.3209e-03, -7.6312e-02, 1.4395e-01, -4.5613e-02, -2.3996e-02, 2.0885e-02),
    4: (-4.3604, -3.5244e-01, 2.7665e-01, -1.0535e-01, -3.8359e-02, 6.5831e-02, 1.134e-02, -3.4421e-02),
    5: (-5.7165, -1.5436e-01, 2.3538e-01, -2.6274e-01, 4.7932e-01, -7.6479e-01, 5.3077e-01, -1.2383e-01),
    6: (-3.2693, -6.8872e-02, -5.9979e-02, 1.5428e-01, -2.6907e-01, 2.7656e-01, -3.9318e-01, 2.678e-01),
    7: (-64.866, -2.6221e-01, -9.1128e-02, 7.0766e-01, -1.0091e+00, 7.5336e-01, -4.4755e-01, 1.8828e-01),
    8: (3.9643, -4.7411e-01, 2.7925e-01, 6.4829e-02, 9.7681e-02, -5.0886e-01, 3.995e-01, -8.4399e-02),
    9: (3408.5, -1.9415e-01, 3.318e-02, 1.3062e-01, -1.534e-01, 7.7638e-02, -2.4055e-02, 1.6059e-03),
    10: (-31.938, -1.3558e-02, -8.8118e-02, -2.7579e-02, 1.3276e-01, -1.0161e-01, 3.3948e-02, -4.3582e-03),
    11: (-217.3, -5.2098e-02, -6.209e-03, -4.1677e-02, 5.7107e-02, -2.4215e-02, 4.262e-03, -2.4642e-04),
    12: (-1556.8, -2.2353e-01, 7.6195e-02, 1.0064e-03, -5.7818e-03, 1.3065e-03, -1.1152e-04, 2.3064e-06),
    13: (-9.9502, -1.1708e-01, 7.0021e-02, -2.4387e-02, 5.4328e-03, -7.6312e-04, 6.0975e-05, -2.0991e-06),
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
