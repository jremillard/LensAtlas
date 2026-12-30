"""Telephoto lens, 7 elements, 28.865 mm, f/4.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.08222

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    5: (-1.0852, 0.00016347, -2.3721e-06, -1.337e-08, 8.6057e-09, -9.7167e-10, 5.5562e-11, -1.6389e-12, 2.36e-14, -1.309e-16),
    6: (0.0, 0.00086255, -0.0001943, 2.1751e-05, -1.4635e-06, 6.4959e-08, -1.8998e-09, 3.4843e-11, -3.6013e-13, 1.5914e-15),
    7: (0.0, 9.7597e-05, -0.00035319, 4.7682e-05, -3.7835e-06, 1.9564e-07, -6.4008e-09, 1.2675e-10, -1.3905e-12, 6.5273e-15),
    8: (0.0, -0.0010345, -0.00043759, 9.471e-05, -9.7916e-06, 5.5086e-07, -1.78e-08, 3.2524e-10, -3.0455e-12, 1.0652e-14),
    9: (0.0, -0.00176, -0.00058595, 0.000159, -1.6749e-05, 9.7136e-07, -3.5543e-08, 8.8492e-10, -1.444e-11, 1.1416e-13),
    10: (0.0, -0.00098128, -0.00019735, -4.1341e-05, 1.861e-05, -2.3831e-06, 1.5388e-07, -5.4672e-09, 1.0192e-10, -7.7936e-13),
    11: (0.0, -0.00077084, 0.0013482, -0.00039995, 6.0523e-05, -5.1642e-06, 2.5857e-07, -7.533e-09, 1.1817e-10, -7.7091e-13),
    12: (0.0, -0.0052463, 0.001769, -0.00022442, 1.1197e-05, 2.8352e-07, -6.4622e-08, 3.3204e-09, -7.6838e-11, 6.9013e-13),
    13: (0.0, -0.00031293, 0.0002825, 9.1893e-05, -2.7801e-05, 3.0163e-06, -1.6959e-07, 5.2626e-09, -8.5623e-11, 5.7126e-13),
    14: (0.0, 0.0039178, -0.0006277, 0.00015181, -2.3407e-05, 2.1958e-06, -1.2536e-07, 4.2268e-09, -7.7025e-11, 5.8349e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 5.5, 1.723),
    (0.0, 5.5, 1.723),
    (0.0, 3.0, None),
    (8.641, 4.136, 1.537),  # 5
    (-17.42, 0.691, None),
    (39.627, 1.199, 1.621),
    (6.05, 0.83, None),
    (131.845, 1.917, 1.679),
    (114.648, 0.231, None),  # 10
    (-10.402, 1.074, 1.642),
    (-8.271, 0.118, None),
    (-6.041, 0.737, 1.571),
    (-6.56, 4.0, None),
    (0.0, 0.0, None),  # 15
    (0.0, 5.5, 1.723),
    (0.0, 5.5, 1.723),
    (0.0, 3.0, None),
    (0.0, 0.11, 1.519),
    (0.0, 5.132738, None),  # 20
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
lens = build(ROWS, angle=8.23)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
