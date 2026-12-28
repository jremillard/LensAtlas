"""US11885932B2/embodiment-1: miniature camera lens, 5 elements, 3.772 mm, f/2.45. RayOptics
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
EPD = 3.772 / 2.45
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.172, None),  # 1: stop
    (1.598, 1.23, (1.545, 55.81)),
    (53.843, 0.091, None),
    (-3.87, 0.218, (1.67, 19.39)),
    (-6.705, 0.272, None),  # 5
    (206.507, 0.402, (1.67, 19.39)),
    (5.036, 0.128, None),
    (5.277, 0.75, (1.6359, 23.82)),
    (-2.864, 0.222, None),
    (16.596, 0.341, (1.6153, 25.94)),  # 10
    (1.322, 0.283, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.44, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.8628, -5.5027e-02, 1.3524e-01, -3.4098e+00, 2.2015e+01, -7.6784e+01, 1.5553e+02, -1.834e+02, 1.1613e+02, -3.0415e+01),
    3: (101.72, -2.5093e-02, -2.146e+00, 1.5486e+01, -6.6312e+01, 1.7957e+02, -3.0559e+02, 3.1612e+02, -1.8199e+02, 4.4902e+01),
    4: (-21.59, 5.0119e-02, -1.9515e+00, 1.1327e+01, -3.5517e+01, 7.0875e+01, -8.9886e+01, 6.8982e+01, -2.9119e+01, 5.2875e+00),
    5: (-101.29, 2.2342e-01, -1.5629e+00, 8.4684e+00, -2.6621e+01, 5.529e+01, -7.58e+01, 6.5472e+01, -3.2031e+01, 6.7194e+00),
    6: (-49.669, 5.4313e-02, -2.0377e-01, -3.6956e-01, 2.6786e+00, -5.9788e+00, 6.9664e+00, -4.4751e+00, 1.4231e+00, -1.5888e-01),
    7: (2.1535, 6.3499e-03, -3.2295e-01, 5.4825e-01, -4.4672e-01, 1.8149e-01, -2.0073e-02, -1.1971e-02, 4.7861e-03, -5.3895e-04),
    8: (-77.19, 8.5292e-02, -2.7816e-01, 2.1181e-01, 5.1506e-02, -2.1849e-01, 1.7129e-01, -6.465e-02, 1.2212e-02, -9.2671e-04),
    9: (-17.248, 1.6051e-01, -3.7212e-01, 3.7049e-01, -2.1934e-01, 8.3313e-02, -2.1254e-02, 3.708e-03, -4.1199e-04, 2.1666e-05),
    10: (-70.712, -1.7338e-01, -1.9188e-01, 2.8958e-01, -1.5997e-01, 5.0448e-02, -9.8918e-03, 1.1943e-03, -8.1322e-05, 2.3889e-06),
    11: (-5.5445, -2.2582e-01, 1.3501e-01, -6.0124e-02, 1.91e-02, -3.9707e-03, 4.6979e-04, -2.0661e-05, -1.0869e-06, 1.0518e-07),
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
