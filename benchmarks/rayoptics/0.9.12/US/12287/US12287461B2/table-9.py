"""Miniature camera lens, 7 elements, 6.6 mm, f/1.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.28787

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7185, -0.00073448, -0.00044377, -3.5809e-05, -1.0387e-06, -2.9789e-06, -1.0848e-06, 5.288e-07, -6.1397e-08, 2.2929e-09),
    2: (-99.0, 0.015688, -0.018897, 0.010025, -0.0035407, 0.00084346, -0.00013307, 1.3331e-05, -7.6611e-07, 1.922e-08),
    4: (80.1368, 0.022117, -0.021357, 0.012482, -0.0044192, 0.0010436, -0.00016564, 1.6956e-05, -1.0144e-06, 2.6791e-08),
    5: (-2.0989, 0.018412, -0.018237, 0.011131, -0.0037973, 0.00097064, -0.00020151, 3.0412e-05, -2.7829e-06, 1.1159e-07),
    6: (-7.712, 0.0079077, -0.011089, 0.0032269, 0.00056985, -0.00046185, 9.1589e-05, -5.9193e-06, -3.2324e-07, 4.3641e-08),
    7: (-99.0, -0.030616, 0.016295, -0.0020568, -0.0012565, 0.00057762, -0.00010132, 7.6703e-06, -1.0413e-07, -9.5753e-09),
    8: (12.5078, -0.0135, 0.0081528, 0.0048913, -0.0051689, 0.0016732, -0.00024341, 1.3736e-05, 0.0, 0.0),
    9: (-99.0, 0.0068976, -0.0064749, 0.0011218, -0.00031321, 0.00018749, -4.5579e-05, 3.752e-06, 0.0, 0.0),
    10: (-4.8609, -0.031965, 0.023703, -0.013292, 0.0048948, -0.00088172, 3.9161e-05, 4.4926e-06, 0.0, 0.0),
    11: (0.3688, -0.065303, 0.029473, -0.015038, 0.0049975, -0.001227, 0.00021799, -4.0942e-05, 0.0, 0.0),
    12: (99.0, -0.023672, 0.001104, -0.005117, 0.002381, -0.00078545, 5.4572e-05, 0.0, 0.0, 0.0),
    13: (40.1951, -0.027513, 0.012762, -0.016916, 0.015059, -0.00894, 0.0031932, -0.00062635, 5.2691e-05, 0.0),
    14: (58.6743, -0.085303, 0.026308, -0.0094518, 0.0044777, -0.0018044, 0.00039525, -3.1655e-05, 0.0, 0.0),
    15: (-24.1905, -0.04059, 0.0070349, -0.00056748, -0.00024521, 7.6954e-05, -9.1829e-06, 4.3216e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.3619, 1.2297, 1.55),  # 1
    (10.58, 0.3953, None),
    (0.0, -0.2944, None),
    (25.5605, 0.45, 1.67),
    (7.351, 0.1778, None),  # 5
    (4.0319, 1.0909, 1.55),
    (-150.0, 0.025, None),
    (13.0243, 0.6118, 1.55),
    (-66.3979, 0.025, None),
    (3.4699, 0.38, 1.67),  # 10
    (2.0217, 0.9747, None),
    (62.2936, 0.7297, 1.67),
    (-12.206, 0.5435, None),
    (-16.2312, 0.75, 1.55),
    (4.4369, 0.1576, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.543, None),  # 17
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=22.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
