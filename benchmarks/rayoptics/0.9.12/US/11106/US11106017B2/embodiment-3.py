"""US11106017B2/embodiment-3: miniature camera lens, 6 elements, 3.606 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.606 / 2
HALF_FIELD = 38.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.738, 0.222, (1.6713, 19.24)),
    (1.199, 0.045, None),
    (1.427, 0.532, (1.5445, 55.99)),
    (11.687, 0.143, None),  # 5
    (2.253, 0.294, (1.5445, 55.99)),
    (3.968, 0.521, None),
    (-3.656, 0.349, (1.8044, 39.59)),
    (-2.426, 0.399, None),
    (-0.852, 0.243, (1.6355, 23.97)),  # 10
    (-1.027, 0.03, None),
    (3.035, 0.871, (1.804, 46.57)),
    (1.707, 0.741, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7576, -1.2865e-01, 7.6348e-02, -6.9312e-02, -2.862e-02, 4.0782e-03, 1.2041e-01, -8.3094e-02),
    3: (-2.9, -1.4679e-01, 2.137e-01, -2.0752e-01, -1.9366e-01, 2.7683e-01, 2.9198e-01, -3.247e-01),
    4: (0.60243, -2.1964e-01, 1.7826e-01, -1.3804e-01, -2.0315e-01, 1.1928e-01, 3.6941e-01, -2.7784e-01),
    5: (-100.0, -1.8686e-01, 1.4546e-01, -1.1474e-01, 8.6955e-02, 4.4418e-03, -1.4492e-01, 1.648e-01),
    6: (-1.6664, -1.6898e-01, 1.2311e-02, -7.8501e-03, 3.4448e-02, 3.6165e-02, -7.0884e-02, 4.3265e-02),
    7: (2.8056, -5.8263e-02, -1.0542e-01, -3.5947e-02, 1.3861e-01, -8.4152e-02, -7.7543e-02, 6.5208e-02),
    8: (0.0, -1.1726e-01, -6.2015e-03, -7.8073e-02, -1.6659e-02, 1.5551e-02, -3.6127e-02, 3.9927e-02),
    9: (3.2516, -9.8627e-02, 1.8597e-02, 1.6482e-02, -2.897e-02, -2.2877e-03, 5.9681e-03, 1.6754e-02),
    10: (-3.1456, -1.31e-01, 3.7138e-02, -3.6524e-02, -2.6586e-03, 1.3484e-02, -1.6396e-03, -1.0093e-03),
    11: (-3.1318, 1.4942e-02, -2.8732e-02, 6.9771e-03, 1.3729e-03, 7.2587e-04, 2.2169e-04, -1.9366e-04),
    12: (-17.471, -9.5062e-02, 1.7023e-02, -2.1935e-04, 1.0297e-05, -1.6384e-05, -2.0362e-05, 3.8241e-06),
    13: (-9.9764, -4.336e-02, 8.4111e-03, -1.4353e-03, 1.2453e-04, -2.8967e-06, -4.2879e-07, 1.3905e-08),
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
