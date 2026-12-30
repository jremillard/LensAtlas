"""Miniature camera lens, 6 elements, 6.369 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.1845

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.033456, -0.0011477, 0.0040143, -0.0061014, 0.0055371, -0.0029, 0.00080243, -9.6897e-05, 0.0, 0.0),
    3: (0.0, -0.0097195, 0.0023109, -0.0021071, 0.0020615, -0.0014098, 0.000445, -5.7841e-05, 0.0, 0.0),
    4: (0.0, -0.038155, 0.015895, -0.0016154, 0.00012215, -0.00063398, 0.00038536, -5.9936e-05, 0.0, 0.0),
    5: (0.0, -0.037592, 0.016202, -0.0023833, 0.0010476, -0.0012685, 0.00060762, -8.8216e-05, 0.0, 0.0),
    6: (0.0, -0.023304, -0.018027, 0.043452, -0.072228, 0.072284, -0.044878, 0.016725, -0.0034129, 0.00029137),
    7: (0.0, -0.0057191, -0.028934, 0.04756, -0.054304, 0.037497, -0.015669, 0.0039041, -0.00053817, 3.1249e-05),
    8: (-2.0588, -0.0071848, 0.025989, -0.022308, 0.009403, -0.0010121, -0.00050683, 0.00016229, -1.1444e-05, -6.2405e-07),
    9: (-5.2752, -0.06059, 0.070812, -0.052635, 0.02867, -0.010559, 0.0025437, -0.0003836, 3.2705e-05, -1.1958e-06),
    10: (-2.5634, -0.071922, 0.045395, -0.025471, 0.0094336, -0.0023829, 0.00040345, -4.369e-05, 2.717e-06, -7.3008e-08),
    11: (-10.05, -0.0051014, 0.003788, -0.0038672, 0.0013422, -0.00026358, 3.1618e-05, -2.2657e-06, 8.8769e-08, -1.4634e-09),
    12: (3.3145, -0.086425, 0.028078, -0.0072053, 0.001243, -0.00013413, 9.0041e-06, -3.675e-07, 8.3833e-09, -8.2244e-11),
    13: (-11.259, -0.036706, 0.010398, -0.0022052, 0.0003042, -2.6752e-05, 1.4983e-06, -5.2163e-08, 1.0364e-09, -9.0157e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.478, None),  # 1: stop
    (2.702, 0.778, 1.5267),
    (10.92677, 0.313, None),
    (137.95965, 0.27, 1.6153),
    (17.24707, 0.399, None),  # 5
    (-27.50813, 1.191, 1.5661),
    (-4.35213, 0.209, None),
    (-2.12037, 0.34, 1.67),
    (-3.4797, 0.51, None),
    (2.19633, 0.62, 1.5346),  # 10
    (3.10503, 1.264, None),
    (13.27857, 0.653, 1.5348),
    (2.79645, 0.557, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.5, None),  # 15
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
lens = build(ROWS, angle=42.075)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
