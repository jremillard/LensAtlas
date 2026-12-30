"""Miniature camera lens, 7 elements, 4.03 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 2.51963

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, 0.001833886, -0.004913779, 0.008183591, -0.009315407, 0.002146906, 0.0007102429, -0.0007206665, 0.0, 0.0),
    3: (0.0, -0.08732262, 0.02125968, -0.03183371, 0.1604416, -0.2114603, 0.1128806, -0.02195085, 0.0, 0.0),
    4: (4.917624, -0.08391951, -0.04338536, 0.06500831, 0.1254239, -0.2309702, 0.1328762, -0.02547925, 0.0, 0.0),
    5: (-0.7134696, 0.02383373, -0.179439, 0.392672, -0.4722582, 0.3523238, -0.1585439, 0.03302828, 0.0, 0.0),
    6: (0.0, 0.04534082, -0.1709044, 0.1394566, -0.1737128, 0.08701916, -0.0144819, 0.0, 0.0, 0.0),
    7: (0.0, 0.1260953, -0.3974138, 0.8386378, -1.228592, 0.9466144, -0.362748, 0.05497897, 0.0, 0.0),
    8: (0.0, 0.01041465, -0.2514462, 0.6823617, -0.8869848, 0.5854609, -0.1794432, 0.01827354, 0.0, 0.0),
    9: (0.0, -0.1272472, 0.1256989, -0.2795687, 0.3702332, -0.2677071, 0.10634, -0.01756361, 0.0, 0.0),
    10: (0.0, -0.1784512, 0.2741462, -0.2662603, 0.1288454, -0.04686733, 0.03244916, -0.02391384, 0.008778938, -0.001169001),
    11: (0.0, -0.3018977, 0.1730977, 0.127898, -0.3690414, 0.3434772, -0.1775737, 0.05386579, -0.008925843, 0.0006214357),
    12: (-8.023641, 0.04712374, -0.1842467, 0.2796696, -0.2629667, 0.1367791, -0.04116458, 0.007410592, -0.0007711494, 3.695013e-05),
    13: (-4.197578, 0.227182, -0.1876279, 0.1427401, -0.1125943, 0.05869267, -0.017982, 0.003164421, -0.0002981245, 1.173055e-05),
    14: (0.0, -0.2710808, 0.193039, -0.1135356, 0.05918396, -0.02161968, 0.004964981, -0.0006819151, 5.12327e-05, -1.630996e-06),
    15: (-6.2352, -0.1485719, 0.1071019, -0.05878938, 0.02254368, -0.005775004, 0.00096126, -0.0001000091, 5.936511e-06, -1.545203e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.43, None),  # 1
    (1.8567, 0.7203, 1.544),
    (6.8455, 0.03, None),
    (4.7091, 0.22, 1.661),
    (3.6151, 0.4753, None),  # 5
    (-15.0, 0.22, 1.614),
    (-27.0, 0.0322, None),
    (11.5529, 0.4088, 1.535),
    (14.1023, 0.2893, None),
    (5.0048, 0.2771, 1.614),  # 10
    (2.4466, 0.0968, None),
    (2.2586, 0.5485, 1.535),
    (-3.1015, 0.3621, None),
    (12.8981, 0.4249, 1.535),
    (1.2975, 0.25, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.4905, None),  # 17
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
lens = build(ROWS, angle=37.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
