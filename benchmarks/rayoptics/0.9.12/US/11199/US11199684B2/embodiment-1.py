"""US11199684B2/embodiment-1: miniature camera lens, 7 elements, 4.595 mm, f/1.55. RayOptics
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
EPD = 4.595 / 1.55
HALF_FIELD = 40.495

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.287, None),  # 1: stop
    (3.135, 0.413, (1.7534, 44.94)),
    (4.647, 0.078, None),
    (3.966, 0.558, (1.5462, 55.82)),
    (8.993, 0.235, None),  # 5
    (6.889, 0.228, (1.6667, 20.53)),
    (3.082, 0.148, None),
    (15.575, 1.002, (1.7534, 44.94)),
    (4.146, 0.078, None),
    (1.839, 0.578, (1.5462, 55.82)),  # 10
    (4.582, 0.249, None),
    (2.455, 0.368, (1.5462, 55.82)),
    (5.902, 0.508, None),
    (1.36, 0.485, (1.5363, 55.69)),
    (1.092, 0.535, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.841, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.47305, -1.2648e-02, -1.8676e-04, -1.8477e-03, 1.3325e-03, -6.2749e-04, 1.997e-04, -3.6087e-05),
    3: (-1.4317, -4.6014e-02, 2.1518e-02, -1.1149e-02, 6.4006e-03, -1.938e-03, 1.7961e-04, -1.7709e-06),
    4: (4.3711, -6.1618e-02, 3.8484e-02, -2.6123e-02, 1.6349e-02, -5.1663e-03, 4.9232e-04, 4.3518e-05),
    5: (28.939, -1.3234e-02, -3.1941e-02, 7.3264e-02, -9.9014e-02, 7.5465e-02, -2.9606e-02, 4.6832e-03),
    6: (20.778, -9.9841e-02, 5.8277e-02, -1.5033e-01, 1.8837e-01, -1.1738e-01, 3.5713e-02, -4.3133e-03),
    7: (2.5662, -7.8197e-02, 8.6046e-02, -1.8444e-01, 1.8791e-01, -1.0232e-01, 2.9084e-02, -3.4372e-03),
    8: (26.23, -1.9327e-02, 7.5043e-02, -1.0717e-01, 6.5085e-02, -1.9299e-02, 3.0081e-03, -2.4163e-04),
    9: (-246.11, -9.2753e-02, 7.7535e-02, -5.6058e-02, 1.7524e-02, -7.769e-04, -6.1038e-04, 8.2468e-05),
    10: (-28.461, -3.5096e-02, -4.0147e-03, 3.7271e-02, -4.2373e-02, 1.9254e-02, -3.8698e-03, 2.7601e-04),
    11: (0.16356, -1.6111e-01, 5.5847e-02, 2.1709e-02, -3.21e-02, 1.3867e-02, -2.8033e-03, 2.2798e-04),
    12: (-13.948, 2.9648e-02, -1.3851e-01, 1.0044e-01, -3.921e-02, 9.2593e-03, -1.3365e-03, 9.2698e-05),
    13: (-146.1, 5.4229e-02, -1.1917e-01, 7.5879e-02, -2.5207e-02, 4.6983e-03, -4.6562e-04, 1.8971e-05),
    14: (-2.4655, -1.5378e-01, 3.8947e-02, -4.0196e-03, -1.2313e-04, 8.3751e-05, -9.0125e-06, 3.3895e-07),
    15: (-2.3618, -1.1027e-01, 3.7238e-02, -8.0267e-03, 1.1098e-03, -9.4688e-05, 4.5228e-06, -9.1804e-08),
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
