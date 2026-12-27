"""US11822058B2/example-3: wide-angle lens, 6 elements, 1.5 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.5 / 2.44
HALF_FIELD = 75.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-15.7782, 0.2573, (1.544, 55.93)),  # 1
    (0.8571, 0.4753, None),
    (5.3716, 0.2934, (1.671, 19.24)),
    (8.8138, 0.0397, None),
    (0.0, -0.0179, None),  # 5: stop
    (6.3437, 0.366, (1.535, 55.69)),
    (-1.2829, 0.02, None),
    (1.6142, 0.5538, (1.544, 55.93)),
    (-1.5129, 0.1491, None),
    (-1.3033, 0.296, (1.661, 20.37)),  # 10
    (-55.1172, 0.2602, None),
    (1.8403, 0.591, (1.535, 55.69)),
    (1.8187, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5736, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 7.100101e-02, -7.175472e-02, 5.041496e-02, -1.211133e-02, -5.047186e-03, 3.045537e-03, -1.927037e-04),
    2: (0.0, 5.148214e-02, 1.559189e+00, -6.871485e+00, 1.093987e+01, 1.814667e+01, -5.477241e+01, 5.664552e+00),
    3: (0.0, -6.631478e-01, -1.850658e+00, 5.899515e+00, -1.267524e+01, -1.460447e+01, 7.666611e+01, -2.42575e+01),
    4: (0.0, -4.955781e-01, -1.304814e-01, 6.626358e-01, 9.497125e+00, -5.985966e+01, 6.866293e+01, 7.676789e+01),
    6: (0.0, 2.860711e-01, 1.136973e+00, -7.961507e-01, -3.273786e+00, 6.748977e+00, -3.731544e+00, 2.955817e+00),
    7: (0.0, 2.045092e-01, 1.015554e-02, 2.769422e+00, -2.566913e+00, 1.101432e+00, -1.108949e+00, 1.264768e+00),
    8: (0.0, -3.426587e-02, 7.480559e-01, -7.950893e+00, 4.650742e+01, -1.385378e+02, 2.063263e+02, -1.250297e+02),
    9: (0.0, 1.011078e-02, -4.296558e-01, 2.376958e+00, -9.460228e-01, -9.733178e+00, 2.177632e+01, -1.55535e+01),
    10: (0.0, 2.806826e-01, 3.891458e-01, -8.228757e+00, 4.115442e+01, -1.043808e+02, 1.265045e+02, -5.756945e+01),
    11: (0.0, 3.101621e-01, 4.042008e-01, -2.019873e+00, 5.090251e+00, -9.063464e+00, 8.956265e+00, -3.548119e+00),
    12: (0.0, -4.938943e-01, 9.032333e-01, -1.803445e+00, 2.562828e+00, -2.191142e+00, 9.866332e-01, -1.784622e-01),
    13: (0.0, -3.455138e-01, 3.223566e-01, -3.193474e-01, 1.923516e-01, -5.751701e-02, 2.854825e-03, 1.31652e-03),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
