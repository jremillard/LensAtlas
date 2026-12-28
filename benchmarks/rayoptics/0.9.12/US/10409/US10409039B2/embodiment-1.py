"""US10409039B2/embodiment-1: miniature camera lens, 6 elements, 3.806 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.806 / 2.1
HALF_FIELD = 38.205

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.131, 0.24, (1.7174, 29.5)),
    (1.612, 0.049, None),
    (1.721, 0.636, (1.5445, 55.99)),
    (-9.072, 0.59, None),  # 5
    (-4.322, 0.484, (1.8211, 24.06)),
    (-59.289, 0.141, None),
    (-2.484, 0.595, (1.5352, 56.09)),
    (-1.496, 0.035, None),
    (3.639, 0.566, (1.5352, 56.09)),  # 10
    (-8.083, 0.698, None),
    (-1.882, 0.24, (1.5352, 56.09)),
    (4.635, 0.215, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.5442, 4.3145e-03, -2.9674e-02, -3.0781e-02, 3.2125e-02, 2.2896e-02, -8.1072e-02, 4.7152e-02),
    3: (-3.703, 1.9806e-02, -2.386e-02, -7.5514e-02, 9.3802e-02, -4.6096e-02, -1.6547e-02, 2.0991e-02),
    4: (-3.1074, 5.7199e-02, 8.924e-03, -3.5405e-02, 3.3323e-02, -2.0751e-03, -2.921e-04, -4.1155e-03),
    5: (0.0, -4.3306e-02, 3.8316e-03, 1.9812e-02, -3.0282e-02, 4.7073e-02, -1.7668e-02, -6.7661e-03),
    6: (0.0, -1.7439e-01, 3.8161e-04, 4.3854e-02, -6.9827e-02, 1.7153e-02, 6.8317e-02, -4.8853e-02),
    7: (0.0, -1.2601e-01, 4.938e-02, -1.1473e-02, 3.7276e-03, 2.3991e-03, -1.5662e-03, 1.5697e-04),
    8: (1.6778, 5.3894e-02, -1.2123e-02, 1.8575e-02, 1.5252e-03, -1.8608e-03, -3.0911e-04, 3.2277e-04),
    9: (-2.2795, -5.3207e-02, 7.519e-03, 5.9094e-03, -9.2201e-04, 8.4571e-05, 3.6253e-04, -4.9227e-06),
    10: (0.0, -3.6804e-02, 2.5454e-03, 5.5294e-04, -2.1239e-04, -4.4286e-05, 5.4068e-07, -1.3281e-06),
    11: (0.0, 8.9761e-03, 6.374e-04, 2.6973e-04, -1.2221e-04, -4.0826e-05, -1.5383e-06, 1.3998e-06),
    12: (-3.8341, -2.8604e-02, 4.7927e-03, 4.0743e-04, -1.0976e-04, -1.2644e-05, -3.1918e-07, 8.6504e-07),
    13: (1.1207, -3.0944e-02, 1.8225e-03, 8.7665e-05, -1.8918e-05, -4.4148e-06, -9.8982e-08, 7.1431e-08),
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
