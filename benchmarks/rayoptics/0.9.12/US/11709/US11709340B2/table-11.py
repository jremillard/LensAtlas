"""Miniature camera lens, 7 elements, 4.16 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 2.29087

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.019401, -0.0062348, 0.0049209, -0.0028311, 0.0011089, -0.00028882, 4.749e-05, -4.452e-06, 1.7956e-07),
    2: (0.0, 0.026383, -0.0085991, 0.021156, -0.026567, 0.020367, -0.0096431, 0.0027524, -0.00043247, 2.8474e-05),
    3: (0.0, -0.015831, 0.01103, -0.0054585, -0.0014039, 0.0042251, -0.0029636, 0.0010527, -0.00019328, 1.4545e-05),
    4: (0.0, -0.048314, 0.017593, -0.042764, 0.091566, -0.11618, 0.083264, -0.03122, 0.0048107, 0.0),
    6: (0.0, -0.01447, 0.0061054, -0.028239, 0.046093, -0.049887, 0.034289, -0.014185, 0.003202, -0.00029341),
    7: (0.0, -0.0068881, -0.032069, 0.068834, -0.10519, 0.099745, -0.059431, 0.021764, -0.0044868, 0.00040009),
    8: (0.0, -0.093653, 0.068307, -0.12736, 0.26266, -0.34595, 0.29086, -0.14836, 0.041143, -0.0047261),
    9: (0.0, 0.043333, -0.31061, 0.45283, -0.413, 0.27125, -0.12453, 0.037395, -0.0066415, 0.00053733),
    10: (0.0, 0.18746, -0.34427, 0.37563, -0.29293, 0.16415, -0.06478, 0.017007, -0.0026525, 0.00018477),
    11: (0.0, 0.026238, 0.0023418, 0.0038237, -0.023501, 0.021949, -0.010017, 0.0025311, -0.00033708, 1.8415e-05),
    12: (-1.0, -0.016232, -0.039623, 0.016968, 0.00076172, -0.0045067, 0.002099, -0.00045254, 4.843e-05, -2.078e-06),
    13: (-1.0, 0.020658, -0.080981, 0.054778, -0.023208, 0.006192, -0.001008, 9.6095e-05, -4.8837e-06, 1.0095e-07),
    14: (-1.0, -0.095934, 0.019466, -0.0037099, 0.00092233, -0.00016789, 1.8301e-05, -1.1606e-06, 3.9901e-08, -5.7802e-10),
    15: (-1.0, -0.084874, 0.024278, -0.0057622, 0.00099435, -0.00011428, 8.3785e-06, -3.7454e-07, 9.2829e-09, -9.7666e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.732, 0.8, 1.68),  # 1
    (-12.7425, 0.03, None),
    (2.2913, 0.9259, 1.55),
    (2.942, 0.285, None),
    (0.0, 0.1203, None),  # 5
    (2.9205, 0.6376, 1.55),
    (-30.2747, 0.788, None),
    (-2.5653, 0.4701, 1.68),
    (-5.3166, 0.03, None),
    (-34.697, 0.6932, 1.55),  # 10
    (24.9124, 0.03, None),
    (2.0187, 0.5739, 1.67),
    (2.5385, 0.1801, None),
    (2.4557, 0.7363, 1.54),
    (2.2619, 0.4715, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.1619, None),  # 17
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
lens = build(ROWS, angle=30.7)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
