"""US10409036B2/embodiment-1: miniature camera lens, 6 elements, 4.22 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.22 / 2.2
HALF_FIELD = 42.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.75, 0.481, (1.5439, 55.95)),
    (6.185, 0.049, None),
    (5.619, 0.312, (1.7174, 29.52)),
    (2.777, 0.35, None),  # 5
    (7.579, 0.58, (1.5439, 55.95)),
    (-4.775, 0.144, None),
    (-3.967, 0.582, (1.6355, 23.97)),
    (-19.776, 0.33, None),
    (2.407, 0.665, (1.5352, 56.12)),  # 10
    (-20.423, 0.799, None),
    (-1.423, 0.199, (1.713, 53.87)),
    (-12.141, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15089, 1.0545e-02, 7.7782e-03, -1.7184e-04, 8.4138e-03, -1.0447e-02, 5.0327e-03, 1.8589e-04),
    3: (17.611, -1.3979e-01, 1.2397e-01, -1.3963e-02, -3.199e-02, -3.7238e-03, -5.9692e-03, 2.878e-03),
    4: (16.316, -1.7032e-01, 1.6634e-01, -5.9e-02, -2.5574e-02, 7.4115e-03, 8.1457e-03, -1.2882e-02),
    5: (4.2582, -6.446e-02, 6.5629e-02, -3.2105e-02, 1.9881e-02, -3.1761e-02, 4.1603e-02, -2.0516e-02),
    6: (0.0, -4.3135e-02, -1.3956e-02, -1.4915e-02, -2.2057e-02, 1.8936e-02, -2.8656e-02, 2.0505e-02),
    7: (5.6699, -7.5772e-02, -1.6674e-02, -5.8044e-03, 2.3157e-05, -1.0289e-02, 1.1731e-02, -4.7594e-03),
    8: (-31.462, -1.3471e-01, 7.2209e-02, -9.4015e-03, 1.3033e-03, 2.2452e-03, -1.6158e-03, -2.766e-05),
    9: (-209.95, -1.1939e-01, 5.9065e-02, -1.3534e-03, -2.0879e-03, -2.9442e-04, 1.1496e-04, -3.2636e-06),
    10: (-3.1512, -6.0881e-02, 5.1338e-03, -9.9739e-04, -1.0225e-03, 6.1227e-04, -1.8627e-04, 2.1444e-05),
    11: (-402.31, 3.9466e-02, -3.1727e-02, 8.9906e-03, -1.554e-03, 1.7829e-04, -1.5728e-05, 8.7301e-07),
    12: (-1.6831, 2.226e-02, -1.5644e-02, 5.8296e-03, -9.879e-04, 8.9965e-05, -4.2214e-06, 7.1927e-08),
    13: (-18.856, 7.3434e-03, -8.058e-03, 2.67e-03, -5.1101e-04, 5.2681e-05, -2.6716e-06, 5.6806e-08),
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
