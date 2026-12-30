"""Miniature camera lens, 9 elements, 5.227 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 2.75105

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-132.54, -0.0060626, -0.0039189, 0.0058893, -0.0030014, 0.00084216, -0.00013105, 9.0483e-06, 3.2898e-08, -2.2312e-08),
    3: (-36.74, -0.010841, -0.0061447, 0.013685, -0.0080035, 0.0026031, -0.00050216, 4.6213e-05, 1.4991e-06, -6.0497e-07),
    5: (-0.90522, -0.016094, 0.0025548, 0.0033552, -0.001361, 0.0001773, -2.3706e-05, 6.133e-06, 8.6635e-06, -3.1118e-06),
    6: (984.3, -0.018777, 0.027677, -0.023396, 0.0098857, -0.0017101, 1.1609e-05, -1.0524e-06, 5.1046e-06, -1.1506e-07),
    7: (-5.703, -0.027255, 0.043504, -0.026703, 0.0083913, -0.0012736, 9.6029e-05, -1.2664e-06, -7.4148e-06, 1.4314e-07),
    8: (-7.9649, 0.033966, -0.020519, 0.022507, -0.012657, 0.002973, -4.0462e-05, -1.5781e-05, -1.5947e-06, -4.2353e-06),
    9: (-13.275, -0.012179, -0.0015063, 0.0025399, -0.00094711, 5.1145e-05, -0.00011594, 4.0118e-05, 2.2776e-06, 3.0754e-06),
    10: (-73.177, 0.0024041, -0.00095426, -0.00026347, 3.1161e-05, 3.0587e-05, -8.1224e-06, -5.3294e-06, -1.706e-06, 1.0066e-06),
    11: (-8.5518, 0.0029528, 0.00077807, 2.3223e-05, -8.5703e-05, -1.803e-05, 2.4917e-05, 1.2473e-05, 6.7127e-07, -3.8356e-06),
    12: (-271.06, -0.003306, -0.0075682, 0.00044272, 0.00031168, -0.00013576, -1.7182e-05, 1.0846e-05, -1.5331e-06, -6.6342e-07),
    13: (16.439, -0.0091604, -0.0052481, 2.6317e-05, -0.00067251, -0.00013654, 3.4223e-05, 1.8372e-05, 1.1332e-07, 1.3838e-07),
    14: (35.957, -0.05439, 0.021133, -0.0064867, -0.0028022, 0.0026437, -0.00075608, 8.6692e-05, 4.577e-07, 4.2369e-08),
    15: (7.8635, -0.014788, 0.025944, -0.019942, 0.0082497, -0.0015222, 9.2182e-05, 7.9275e-07, -1.7964e-07, -3.5027e-08),
    16: (-396.71, -0.024341, 0.017589, -0.0075374, 0.002487, -0.00047395, 3.6728e-05, -1.8222e-07, 3.0921e-10, -3.2605e-09),
    17: (-4.3846, -0.010329, -0.0045234, -0.0005158, 9.118e-05, -8.2625e-06, 4.5223e-06, -2.5506e-07, -1.1532e-09, -7.2952e-10),
    18: (-5.503, 0.018352, -0.013473, 0.0021916, -0.00016154, 7.7244e-06, -4.6023e-07, 1.713e-08, 2.6487e-11, 4.1079e-12),
    19: (6.7968, -0.084039, 0.017069, -0.0011528, -3.4418e-05, 9.2898e-06, -4.8217e-07, 8.3429e-09, -2.4131e-12, -5.2125e-13),
    20: (-1.1163, -0.080433, 0.020544, -0.0039451, 0.0004886, -3.6218e-05, 1.448e-06, -2.3839e-08, -2.906e-14, 8.5744e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.995, None),  # 1
    (42.448, 0.536, 1.64),
    (5.875, 0.459, None),
    (0.0, -0.33, None),  # 4: stop
    (2.369, 0.689, 1.5444),  # 5
    (53.893, 0.149, None),
    (2.405, 0.354, 1.64),
    (2.08, 0.413, None),
    (5.844, 0.388, 1.5444),
    (-27.41, 0.138, None),  # 10
    (-8.454, 0.22, 1.5444),
    (13.937, 0.208, None),
    (11.294, 0.58, 1.5444),
    (-11.465, 0.103, None),
    (-5.865, 0.23, 1.64),  # 15
    (-14.91, 0.142, None),
    (2.531, 0.577, 1.5444),
    (4.572, 0.749, None),
    (15.763, 0.864, 1.5308),
    (2.407, 0.487, None),  # 20
    (0.0, 0.21, 1.5168),
    (0.0, 0.215, None),  # 22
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
lens = build(ROWS, angle=40.305)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
