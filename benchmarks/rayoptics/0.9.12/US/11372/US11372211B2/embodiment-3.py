"""US11372211B2/embodiment-3: miniature camera lens, 6 elements, 4.232 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.232 / 2
HALF_FIELD = 34.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.401, None),  # 1: stop
    (10.259, 0.336, (1.5462, 55.95)),
    (50.294, 0.07, None),
    (1.371, 0.289, (1.6682, 20.4)),
    (1.049, 0.272, None),  # 5
    (4.466, 0.494, (1.5462, 55.95)),
    (1.75, 0.027, None),
    (1.49, 0.29, (1.6682, 20.4)),
    (1.966, 0.162, None),
    (2.858, 0.556, (1.5462, 55.95)),  # 10
    (-2.153, 2.199, None),
    (20.488, 0.424, (1.5142, 56.26)),
    (1.694, 0.35, None),
    (0.0, 0.21, (1.5183, 64.17)),
    (0.0, 0.196, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-615.45, 2.7373e-01, -8.6403e-02, -1.1162e-01, 2.9105e-01, -2.7367e-01, 1.3005e-01, -2.2845e-02),
    3: (-423660.0, 3.4251e-01, 2.2244e-02, -2.4539e-01, 4.2203e-01, -2.7861e-01, -3.0158e-02, 1.3474e-01),
    4: (-2.7248, -1.8094e-01, 4.3239e-01, -3.9158e-01, 5.0176e-02, 1.6619e-01, -9.0643e-02, 1.6971e-03),
    5: (-4.8373, -1.4927e-01, 3.6905e-01, -7.1041e-01, 1.5973e+00, -2.5e+00, 2.1073e+00, -7.0673e-01),
    6: (11.722, -1.1725e-01, 1.9233e-02, 2.1346e-01, -8.1982e-01, 1.5785e+00, -1.429e+00, 4.8505e-01),
    7: (-232.13, -4.2287e-01, -5.2804e-03, 1.3811e+00, -2.7581e+00, 2.4406e+00, -1.0588e+00, 1.9497e-01),
    8: (-112.78, -6.457e-01, 4.1488e-01, 8.1055e-02, 4.1548e-01, -1.6616e+00, 1.6431e+00, -5.1146e-01),
    9: (-41.691, -2.9198e-01, -4.978e-02, 6.6427e-01, -1.0262e+00, 8.7509e-01, -4.1645e-01, 8.6526e-02),
    10: (-38.997, -6.3202e-02, 1.2007e-03, -9.9787e-02, 3.1996e-01, -2.9776e-01, 1.2204e-01, -1.8982e-02),
    11: (-2.8215, -2.2547e-02, 6.7072e-02, -1.5173e-01, 1.6977e-01, -8.0343e-02, 1.8173e-02, -1.5246e-03),
    12: (125.18, -2.9556e-01, 1.2357e-01, -1.1238e-02, -1.5592e-02, 5.8553e-03, -6.0092e-04, -1.2091e-05),
    13: (-7.1883, -1.7516e-01, 1.1098e-01, -4.9618e-02, 1.4095e-02, -2.4445e-03, 2.3553e-04, -9.6415e-06),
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
