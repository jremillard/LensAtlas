"""US11966025B2/table-1: miniature camera lens, 9 elements, 3.886 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.886 / 1.9
HALF_FIELD = 36.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.313, None),  # 1: stop
    (1.748, 0.202, (1.544, 55.9)),
    (1.439, 0.029, None),
    (1.51, 0.543, (1.544, 55.9)),
    (22.547, 0.047, None),  # 5
    (3.454, 0.228, (1.639, 23.5)),
    (1.789, 0.166, None),
    (4.815, 0.428, (1.544, 55.9)),
    (-25.27, 0.158, None),
    (-10.623, 0.226, (1.544, 55.9)),  # 10
    (-11.639, 0.171, None),
    (-33.13, 0.305, (1.544, 55.9)),
    (-11.176, 0.076, None),
    (-2.571, 0.333, (1.639, 23.5)),
    (-3.33, 0.034, None),  # 15
    (2.491, 0.554, (1.544, 55.9)),
    (4.457, 0.438, None),
    (8.036, 0.419, (1.535, 55.7)),
    (1.69, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),  # 20
    (0.0, 0.099, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.080064, -5.8836e-03, -2.4711e-02, 5.2026e-02, -6.526e-02, 4.4161e-02, -1.2017e-02, 1.8918e-04),
    3: (-0.36131, -2.5941e-02, -9.2054e-03, -5.2222e-03, 2.4631e-04, 4.9127e-03, 4.6166e-03, -1.228e-03),
    4: (-0.15938, -1.2659e-02, -9.4994e-03, -2.3071e-03, 7.3474e-04, 1.0616e-03, 3.5343e-04, 2.2093e-04),
    5: (187.58, -1.2067e-01, 3.5659e-01, -5.0019e-01, 3.7422e-01, -1.5569e-01, 2.3409e-02, 2.7739e-03),
    6: (-46.11, -1.5901e-01, 3.9381e-01, -5.2132e-01, 3.7235e-01, -1.4791e-01, 3.0621e-02, -1.7344e-03),
    7: (-15.57, 1.1323e-01, -2.3058e-01, 4.7282e-01, -5.462e-01, 3.293e-01, -5.8454e-02, -1.0271e-02),
    8: (-4.7838, -6.0823e-03, -1.9613e-02, 3.4107e-02, -2.8252e-02, 3.056e-02, -5.1094e-03, 5.2875e-04),
    9: (487.34, -9.7748e-03, -3.2182e-02, 3.7837e-03, -4.5516e-04, 3.6338e-03, 2.0718e-04, -1.8453e-03),
    10: (90.669, -5.1694e-02, 1.8837e-03, -1.8048e-02, -6.9025e-03, -2.667e-03, -1.6381e-03, -1.104e-03),
    11: (77.114, -4.7355e-02, -2.0001e-02, 5.3041e-03, -1.1477e-02, -4.6245e-03, -7.1141e-04, 1.9341e-03),
    12: (-6565.2, -6.3612e-02, -6.3344e-02, -3.0501e-02, 3.5393e-03, 1.5097e-03, 1.7324e-03, 1.1516e-03),
    13: (72.417, -1.3624e-01, 1.0389e-01, -1.2664e-01, -1.2461e-01, 3.094e-01, -2.0435e-01, 4.6563e-02),
    14: (0.65606, -1.5769e-02, 2.3163e-01, -4.2989e-01, 3.973e-01, -1.7417e-01, 2.4607e-02, 1.1562e-03),
    15: (-37.412, -1.49e-01, 2.563e-01, -3.0543e-01, 2.176e-01, -8.0413e-02, 1.1723e-02, -2.6436e-05),
    16: (-12.535, -6.2328e-02, 4.8671e-02, -9.6789e-02, 5.2489e-02, -1.5773e-02, 2.8711e-03, -1.4645e-04),
    17: (-36.678, -1.7602e-02, 9.8385e-03, -2.5881e-02, 1.1269e-02, -1.7364e-03, 8.1882e-05, 2.3007e-07),
    18: (-14.856, -3.4168e-01, 1.869e-01, -5.8616e-02, 1.3553e-02, -2.2717e-03, 2.2987e-04, -1.073e-05),
    19: (-3.2686, -2.3348e-01, 1.584e-01, -7.4792e-02, 2.2822e-02, -4.1802e-03, 4.1402e-04, -1.7088e-05),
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
