"""US11835688B2/embodiment-2: miniature camera lens, 6 elements, 5.944 mm, f/1.91. RayOptics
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
EPD = 5.944 / 1.91
HALF_FIELD = 40.665

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.513, None),  # 1: stop
    (2.413, 0.86, (1.5444, 55.82)),
    (15.216, 0.411, None),
    (316.308, 0.303, (1.67, 19.39)),
    (6.124, 0.313, None),  # 5
    (9.686, 0.484, (1.5444, 55.82)),
    (10.744, 0.187, None),
    (6.244, 0.427, (1.5876, 29.04)),
    (5.427, 0.369, None),
    (4.708, 0.791, (1.5346, 55.69)),  # 10
    (-682.984, 0.859, None),
    (8.466, 1.304, (1.5346, 55.69)),
    (2.48, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.232, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.69095, 1.5617e-03, 1.794e-02, -4.7902e-02, 7.3815e-02, -6.9428e-02, 4.0253e-02, -1.407e-02, 2.7144e-03, -2.2229e-04),
    3: (41.386, -4.4386e-03, -1.0842e-02, 3.3148e-02, -6.2172e-02, 7.046e-02, -4.9355e-02, 2.0778e-02, -4.8153e-03, 4.715e-04),
    4: (99.0, 3.7648e-03, 9.4838e-03, 2.7823e-03, -2.8626e-02, 5.7947e-02, -6.0274e-02, 3.5138e-02, -1.0878e-02, 1.3966e-03),
    5: (5.622, 3.599e-03, 3.1073e-02, -6.3559e-02, 1.1136e-01, -1.2938e-01, 9.9212e-02, -4.7982e-02, 1.3238e-02, -1.5681e-03),
    6: (38.057, -1.9907e-02, -1.7497e-02, 6.0428e-02, -1.5489e-01, 2.1981e-01, -1.8851e-01, 9.6562e-02, -2.7346e-02, 3.3037e-03),
    7: (10.231, -4.4653e-02, 4.1748e-02, -4.721e-02, 3.1318e-02, -1.3987e-02, 3.8151e-03, -5.7756e-04, 4.4657e-05, -2.3355e-06),
    8: (7.0083, -1.0267e-01, 8.2785e-02, -7.3812e-02, 5.2183e-02, -2.7132e-02, 9.7009e-03, -2.1753e-03, 2.7087e-04, -1.4237e-05),
    9: (4.335, -1.11e-01, 6.9236e-02, -5.5128e-02, 3.4618e-02, -1.575e-02, 4.9342e-03, -9.7008e-04, 1.056e-04, -4.8307e-06),
    10: (1.7422, -4.2926e-02, 2.2005e-02, -1.7354e-02, 9.5237e-03, -3.9338e-03, 1.0974e-03, -1.8849e-04, 1.7831e-05, -7.0595e-07),
    11: (9.3855, -1.3723e-02, 8.7576e-03, -2.2852e-03, -1.4639e-04, 1.8381e-04, -3.9524e-05, 4.1597e-06, -2.2547e-07, 5.0779e-09),
    12: (1.7316, -5.9434e-02, 1.0029e-02, -8.0265e-04, 3.8249e-05, -1.7686e-06, 1.1444e-07, -5.7311e-09, 1.5099e-10, -1.5754e-12),
    13: (-4.5624, -2.5152e-02, 5.5307e-03, -9.5915e-04, 1.2005e-04, -1.0365e-05, 5.7562e-07, -1.9176e-08, 3.4599e-10, -2.595e-12),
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
