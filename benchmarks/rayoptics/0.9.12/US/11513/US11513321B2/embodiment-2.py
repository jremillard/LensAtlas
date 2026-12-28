"""US11513321B2/embodiment-2: miniature camera lens, 8 elements, 7.4 mm, f/1.95. RayOptics 0.9.12.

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
EPD = 7.4 / 1.95
HALF_FIELD = 43.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.399, None),  # 1: stop
    (3.702, 0.303, (1.5444, 55.82)),
    (4.184, 0.418, None),
    (6.804, 0.252, (1.6501, 21.44)),
    (6.56, 0.02, None),  # 5
    (7.007, 0.956, (1.5444, 55.82)),
    (-10.574, 0.265, None),
    (16.16, 0.26, (1.67, 19.39)),
    (8.53, 0.899, None),
    (39.734, 0.3, (1.67, 19.39)),  # 10
    (25.444, 0.46, None),
    (6.619, 0.505, (1.6359, 23.82)),
    (4.425, 0.591, None),
    (3.532, 1.263, (1.5661, 37.71)),
    (35.004, 1.591, None),  # 15
    (-4.536, 0.7, (1.5844, 28.22)),
    (12.587, 0.383, None),
    (0.0, 0.21, (1.5168, 64.21)),
    (0.0, 0.253, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.3989, 3.3247e-04, -2.9922e-03, 3.3996e-03, -3.1639e-03, 1.7851e-03, -6.4389e-04, 1.4375e-04, -1.7938e-05, 9.4128e-07),
    3: (-0.40814, -1.532e-03, -5.0265e-03, 6.5291e-03, -6.4439e-03, 4.0322e-03, -1.6138e-03, 3.9916e-04, -5.4726e-05, 3.1193e-06),
    4: (9.6697, -1.1045e-02, -1.0854e-02, 9.7806e-03, -6.3284e-03, 2.8549e-03, -8.7358e-04, 1.7465e-04, -2.0116e-05, 9.2357e-07),
    5: (-15.053, 3.1827e-02, -6.6602e-02, 6.4256e-02, -3.7739e-02, 1.4259e-02, -3.5195e-03, 5.6313e-04, -5.4794e-05, 2.5181e-06),
    6: (10.108, 3.2212e-02, -6.6754e-02, 6.3609e-02, -3.5756e-02, 1.2183e-02, -2.4604e-03, 2.5899e-04, -7.9017e-06, -5.1187e-07),
    7: (1.7218, -7.5507e-03, -7.6379e-04, 1.9367e-03, -1.2287e-03, 4.8554e-04, -1.3292e-04, 2.4495e-05, -2.795e-06, 1.4358e-07),
    8: (37.23, -1.412e-03, -2.6016e-03, 3.4503e-03, -1.7052e-03, 4.5593e-04, -5.8996e-05, 4.0458e-07, 7.243e-07, -5.5423e-08),
    9: (7.9098, 2.1377e-03, -2.577e-03, 2.185e-03, -8.5009e-04, 1.3405e-04, 1.3467e-05, -8.908e-06, 1.322e-06, -6.8928e-08),
    10: (145.81, 1.0285e-02, -1.6678e-02, 5.5951e-03, -1.7474e-05, -7.3928e-04, 2.9781e-04, -5.785e-05, 5.7918e-06, -2.3807e-07),
    11: (95.25, 1.7529e-02, -2.1539e-02, 7.8031e-03, -1.3164e-03, -8.3645e-05, 8.6507e-05, -1.749e-05, 1.6182e-06, -5.8243e-08),
    12: (-66.518, 1.0546e-02, -4.015e-03, 7.7324e-04, -1.1374e-04, 1.7025e-05, -3.4346e-06, 5.0381e-07, -3.8567e-08, 1.1639e-09),
    13: (-30.536, -1.1601e-02, 5.2311e-03, -1.9254e-03, 4.8647e-04, -8.2672e-05, 9.0337e-06, -6.0435e-07, 2.2451e-08, -3.5358e-10),
    14: (-9.9372, -2.0865e-03, 7.0913e-05, -1.4145e-04, 2.3836e-05, -2.6654e-06, 2.0014e-07, -7.9096e-09, 9.2844e-11, 1.5697e-12),
    15: (23.307, -5.7732e-04, -1.3657e-04, -4.3932e-05, 4.7012e-06, -7.4743e-08, -9.2414e-09, 4.9298e-10, -9.1746e-12, 3.9891e-14),
    16: (-0.64007, -1.0746e-02, 1.3983e-03, -9.8296e-05, 9.3495e-06, -7.5834e-07, 3.6738e-08, -1.0126e-09, 1.4825e-11, -9.1072e-14),
    17: (2.8938, -7.0729e-03, 2.6433e-04, 1.2313e-05, -2.1431e-06, 1.2851e-07, -4.4673e-09, 9.2649e-11, -1.0442e-12, 4.7734e-15),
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
