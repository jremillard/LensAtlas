"""US11333851B2/embodiment-1: miniature camera lens, 6 elements, 3.687 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.687 / 2.1
HALF_FIELD = 41.245

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.06, None),  # 1: stop
    (2.2, 0.254, (1.6713, 19.24)),
    (2.3, 0.079, None),
    (2.569, 0.551, (1.5449, 55.93)),
    (-3.082, 0.035, None),  # 5
    (-10.783, 0.526, (1.6713, 19.24)),
    (2.867, 0.249, None),
    (10.273, 0.32, (1.651, 21.51)),
    (17.525, 0.387, None),
    (-4.999, 0.597, (1.5449, 55.93)),  # 10
    (-1.028, 0.291, None),
    (22.893, 0.528, (1.5449, 55.93)),
    (1.136, 0.891, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.7796, -6.4869e-02, -1.7682e-01, 5.3076e-01, -3.3161e-01, -1.785e+00, 3.3175e+00, -1.6814e+00),
    3: (-7.741, -1.1444e-01, -9.8027e-03, -3.5438e-02, -4.3387e-02, 6.7037e-02, 1.2885e-01, -1.6664e-01),
    4: (-2.6405, -5.9287e-02, 3.9852e-02, -3.8396e-02, 1.479e-01, 4.4912e-02, -1.3905e-01, 1.8629e-02),
    5: (-0.51456, 1.5031e-02, -3.1877e-02, 1.7216e-02, 5.3605e-02, 5.8675e-02, -3.9699e-02, -4.6028e-02),
    6: (0.0, -5.1698e-02, -6.9396e-02, 4.4961e-02, 7.3471e-03, 1.82e-04, -6.9051e-02, 4.0201e-02),
    7: (-11.212, 3.7114e-03, -2.6628e-03, -1.2e-03, -4.5832e-03, -1.8083e-03, 7.659e-04, -1.1586e-03),
    8: (-14.912, -1.0217e-01, 2.9296e-02, 1.5422e-02, -7.2754e-04, -1.8909e-03, -9.2061e-04, -1.7158e-03),
    9: (0.0, -1.0988e-01, 1.7047e-03, 1.0906e-03, 5.8165e-03, -6.8996e-04, -8.2754e-04, 1.3469e-03),
    10: (6.7066, -2.0703e-02, -1.632e-02, 4.8333e-03, -4.4349e-03, 1.0426e-03, -2.5533e-04, 1.1307e-04),
    11: (-3.1912, -5.992e-02, 2.0449e-02, 4.6582e-03, -1.7082e-03, 3.0676e-05, 1.669e-05, 1.6922e-06),
    12: (0.0, -5.3894e-02, 1.2781e-02, -1.287e-03, 8.0574e-05, -3.0691e-06, -2.0019e-07, 2.4316e-08),
    13: (-5.8437, -3.7062e-02, 7.8693e-03, -1.2557e-03, 9.6674e-05, -1.2194e-06, -3.9614e-07, 2.5411e-08),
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
