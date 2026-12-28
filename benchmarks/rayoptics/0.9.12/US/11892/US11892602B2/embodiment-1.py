"""US11892602B2/embodiment-1: miniature camera lens, 8 elements, 6.166 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 6.166 / 2.8
HALF_FIELD = 28.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.45, None),  # 1: stop
    (1.528, 0.713, (1.5346, 55.69)),
    (11.855, 0.03, None),
    (6.237, 0.24, (1.6359, 23.82)),
    (3.273, 0.134, None),  # 5
    (9.983, 0.24, (1.6501, 21.44)),
    (9.027, 0.158, None),
    (-6.337, 0.408, (1.6153, 25.94)),
    (-4.425, 0.132, None),
    (-8.298, 0.439, (1.67, 19.39)),  # 10
    (11.409, 0.431, None),
    (6.558, 0.254, (1.5346, 55.69)),
    (2.932, 0.365, None),
    (-10.637, 0.933, (1.6153, 25.94)),
    (-5.749, 0.03, None),  # 15
    (3.498, 0.536, (1.5346, 55.69)),
    (2.642, 0.2, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.839, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.044634, 5.4574e-03, -6.8226e-04, 1.0344e-02, -1.3228e-02, 6.5075e-03, -9.5307e-04, -1.0313e-03, 1.1708e-03, -1.0611e-03),
    3: (81.639, -3.1819e-02, 2.1921e-01, -5.7538e-01, 8.4835e-01, -7.7168e-01, 4.3568e-01, -1.5493e-01, 3.19e-02, -2.5643e-03),
    4: (27.398, -6.502e-02, 2.3782e-01, -5.8584e-01, 8.6711e-01, -7.5225e-01, 3.7891e-01, -1.032e-01, 1.1951e-02, -5.7584e-05),
    5: (-36.039, 1.0157e-01, -1.7742e-01, 4.321e-01, -9.6035e-01, 1.6672e+00, -1.8769e+00, 1.2674e+00, -4.6603e-01, 7.2027e-02),
    6: (-29.087, -2.0425e-02, -6.1645e-02, 2.2675e-01, -4.3794e-01, 5.3313e-01, -3.7097e-01, 1.2642e-01, 0.0, 0.0),
    7: (-99.9, -2.1737e-02, -7.0837e-02, 3.2545e-01, -6.541e-01, 8.1172e-01, -5.9331e-01, 2.1523e-01, 0.0, 0.0),
    8: (34.843, -3.1477e-02, -4.4822e-02, 1.7981e-01, -3.8338e-01, 4.0436e-01, -2.7791e-01, 8.4515e-02, 0.0, 0.0),
    9: (8.7494, -1.8218e-02, -8.8513e-02, 1.93e-01, -3.8509e-01, 5.1276e-01, -4.3477e-01, 1.763e-01, 0.0, 0.0),
    10: (72.318, -6.1055e-02, -1.079e-01, 1.8496e-01, -3.7291e-01, 6.4669e-01, -6.5934e-01, 3.0032e-01, 0.0, 0.0),
    11: (-94.489, -2.2942e-02, -1.5627e-03, 5.0702e-03, 6.9121e-03, 1.889e-02, -2.9037e-02, 1.0365e-02, 0.0, 0.0),
    12: (22.944, -2.6494e-01, 1.6567e-01, -1.3662e-01, 2.3116e-01, -4.1139e-01, 4.8312e-01, -3.3183e-01, 1.2143e-01, -1.8612e-02),
    13: (-23.59, -1.3285e-01, -1.123e-02, 1.2189e-01, -1.5912e-01, 1.1798e-01, -4.7218e-02, 7.942e-03, 2.5635e-04, -1.7943e-04),
    14: (29.195, 5.3476e-02, -1.0412e-01, 8.8195e-02, -5.7792e-02, 3.166e-02, -1.2591e-02, 3.2148e-03, -4.6244e-04, 2.8309e-05),
    15: (-26.149, -3.22e-02, 1.8904e-02, -2.834e-02, 1.9172e-02, -7.6535e-03, 2.0606e-03, -3.8128e-04, 4.4051e-05, -2.3263e-06),
    16: (-16.501, -1.2667e-01, 6.1899e-02, -3.3648e-02, 1.1555e-02, -1.6953e-03, -6.5788e-05, 5.6341e-05, -7.0655e-06, 2.9724e-07),
    17: (-5.7442, -1.0805e-01, 5.617e-02, -2.6071e-02, 9.1702e-03, -2.2916e-03, 3.9233e-04, -4.3573e-05, 2.8177e-06, -8.0522e-08),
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
