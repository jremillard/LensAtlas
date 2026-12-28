"""US11314046B2/embodiment-3: miniature camera lens, 6 elements, 5.402 mm, f/1.75. RayOptics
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
EPD = 5.402 / 1.75
HALF_FIELD = 36.085

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.502, None),  # 1: stop
    (2.479, 0.864, (1.5444, 55.82)),
    (5.834, 0.065, None),
    (5.653, 1.175, (1.6701, 19.39)),
    (4.796, 0.39, None),  # 5
    (5.476, 0.25, (1.5444, 55.82)),
    (9.888, 0.241, None),
    (-7.747, 0.29, (1.6449, 22.54)),
    (57.299, 0.122, None),
    (10.277, 1.3, (1.5444, 55.82)),  # 10
    (-2.253, 0.163, None),
    (-16.382, 1.122, (1.5444, 55.82)),
    (2.179, 0.597, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.324, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.43292, 1.5598e-03, 2.5262e-03, -2.8009e-03, 1.9295e-03, -2.8937e-04, -4.6276e-04, 3.1715e-04, -8.3008e-05, 7.8212e-06),
    3: (-39.272, -2.0152e-02, 1.0562e-02, -1.6124e-03, -5.1427e-03, 6.8268e-03, -4.6916e-03, 1.8848e-03, -4.1583e-04, 3.8736e-05),
    4: (-16.81, -2.5411e-02, 1.1682e-02, -2.2341e-03, -1.3879e-03, 1.7576e-03, -1.0919e-03, 4.2659e-04, -9.3923e-05, 8.8887e-06),
    5: (3.2927, -9.7545e-03, 2.5549e-03, 7.2235e-04, -1.5833e-03, 1.151e-03, -5.1762e-04, 1.4198e-04, -2.1749e-05, 1.2503e-06),
    6: (-38.512, -2.0842e-02, -2.0233e-03, 1.0205e-02, -3.5621e-02, 5.2224e-02, -4.4154e-02, 2.1818e-02, -5.8733e-03, 6.6576e-04),
    7: (-58.808, -2.5483e-02, 3.7779e-04, 8.1827e-03, -1.6754e-02, 1.5107e-02, -8.0161e-03, 2.5568e-03, -4.5225e-04, 3.4021e-05),
    8: (21.785, 1.5893e-05, 2.7646e-05, 6.1076e-06, 3.6109e-06, 3.1693e-07, -3.3397e-07, -2.9925e-07, -1.2707e-07, -1.1265e-07),
    9: (-200.0, -1.5014e-02, 1.3871e-03, -2.3295e-04, 1.1112e-04, -5.0943e-05, 1.3546e-05, -1.8563e-06, 1.1581e-07, -4.9239e-09),
    10: (-199.98, 1.0361e-02, -8.46e-03, 2.1645e-03, 7.7456e-05, -2.2852e-04, 7.0685e-05, -1.0885e-05, 8.5659e-07, -2.6941e-08),
    11: (-2.5217, 2.1726e-02, -7.186e-03, 6.7769e-04, 4.855e-04, -1.8088e-04, 2.68e-05, -2.0129e-06, 7.4878e-08, -1.0683e-09),
    12: (-9.301, -2.4588e-02, 8.28e-04, 1.208e-03, -2.5501e-04, 2.5581e-05, -1.4974e-06, 5.2385e-08, -1.0191e-09, 8.5078e-12),
    13: (-4.5463, -3.1735e-02, 8.5845e-03, -1.7039e-03, 2.3391e-04, -2.1444e-05, 1.2076e-06, -3.7159e-08, 4.8792e-10, -5.4164e-13),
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
