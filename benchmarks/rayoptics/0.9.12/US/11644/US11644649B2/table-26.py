"""Miniature camera lens, 6 elements, 6 mm. RayOptics 0.9.12.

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
EPD = 1.47083

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0733, -0.0028475, 0.0036954, -0.012819, 0.024664, -0.026291, 0.012884, -0.002514),
    2: (64.1211, -0.037993, 0.20471, -0.46319, 0.56761, -0.3782, 0.12887, -0.017703),
    3: (9.6846, -0.075868, 0.22486, -0.47154, 0.59115, -0.34007, 0.064343, 0.0039566),
    4: (0.9521, -0.031391, 0.091137, -0.27362, 0.87801, -1.3716, 1.3304, -0.55413),
    6: (-109.8026, -0.0058708, -0.1624, 0.31278, 0.0020134, -0.092292, 0.11933, -0.10614),
    7: (99.0, 0.0052723, -0.20733, 0.16324, 0.79041, -1.7364, 1.7394, -0.70886),
    8: (-17.7816, 0.015867, -0.11623, -0.23542, 1.0443, -1.557, 1.1576, -0.34053),
    9: (3.1902, 0.022774, -0.087616, -0.090804, 0.33087, -0.38094, 0.20134, -0.03414),
    10: (3.1223, 0.085206, -0.35841, 0.30782, -0.18784, 0.014065, 0.063937, -0.019294),
    11: (2.6686, 0.11879, -0.32346, 0.32518, -0.23047, 0.11784, -0.033225, 0.0036623),
    12: (-0.3598, 0.0034838, -0.010903, 0.014092, -0.0075202, 0.0023858, -0.0003922, 2.5498e-05),
    13: (11.453, -0.063137, 0.015928, -0.0040396, 0.002235, -0.00091388, 0.00016644, -1.0269e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6761, 0.8677, 1.55),  # 1
    (-62.2844, 0.03, None),
    (7.2939, 0.21, 1.67),
    (2.3854, 0.2644, None),
    (0.0, 0.1931, None),  # 5
    (-74.1635, 0.21, 1.55),
    (-2392.2162, 0.3152, None),
    (-7.0304, 0.3376, 1.65),
    (-3.7692, 0.8962, None),
    (-2.4885, 0.2126, 1.55),  # 10
    (-5.0275, 0.8866, None),
    (-2.7513, 0.2829, 1.55),
    (-11.5813, 0.3017, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3019, None),  # 15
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
lens = build(ROWS, angle=23.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
