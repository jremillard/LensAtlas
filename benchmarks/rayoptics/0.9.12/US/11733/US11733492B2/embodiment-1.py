"""Wide-angle lens, 7 elements, 4.884 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 2.59787

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.6683, 0.050481, -0.024109, 0.017372, -0.0085527, 0.0028672, -0.000632, 8.7035e-05, -6.7238e-06, 2.195e-07),
    3: (0.92102, 0.052827, -0.025731, 0.025492, -0.016897, 0.0074833, -0.0021125, 0.00035987, -3.2639e-05, 1.1244e-06),
    4: (0.19112, -0.013997, -0.0038474, 0.025091, -0.042623, 0.043957, -0.028955, 0.01168, -0.0026068, 0.00024021),
    5: (0.54282, -0.031188, 0.011484, 0.0059735, -0.023682, 0.028012, -0.018738, 0.0073754, -0.0016299, 0.00015606),
    7: (-150.0, -0.015475, -0.011305, 0.031429, -0.068212, 0.093841, -0.083045, 0.044359, -0.013062, 0.0016238),
    8: (-10.179, -0.062802, 0.0020805, 0.032744, -0.073329, 0.092274, -0.071516, 0.03269, -0.008066, 0.00082716),
    9: (-1.5068, -0.09807, 0.016704, -0.018548, 0.02341, -0.0057632, -0.011497, 0.010261, -0.0032265, 0.00035467),
    10: (-150.0, -0.030307, -0.0019153, 0.0065733, -0.0099009, 0.0094036, -0.0053031, 0.0017254, -0.00029559, 2.0624e-05),
    11: (-0.18392, 0.051444, -0.014446, -0.0013296, 0.0018517, -0.00019978, -0.00027022, 0.0001299, -2.3011e-05, 1.4659e-06),
    12: (150.0, -0.10845, 0.060485, -0.028632, 0.011775, -0.003648, 0.00075876, -9.6492e-05, 6.6766e-06, -1.9082e-07),
    13: (-11.635, 0.012318, 2.5856e-05, -0.0079703, 0.0046641, -0.0014, 0.00024393, -2.4885e-05, 1.3858e-06, -3.2598e-08),
    14: (-1.3877, 0.18307, -0.092514, 0.026801, -0.0050108, 0.00059364, -4.1966e-05, 1.5436e-06, -1.732e-08, -2.8709e-10),
    15: (-0.32882, -0.048307, -0.0078065, 0.0052355, -0.00098572, 0.00010128, -6.3455e-06, 2.4324e-07, -5.2722e-09, 4.9716e-11),
    16: (-4.3916, -0.038071, 0.0079332, -0.0011184, 0.00012076, -9.8867e-06, 5.5495e-07, -1.9327e-08, 3.7088e-10, -2.9898e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.175, None),  # 1
    (-3.626, 0.331, 1.5444),
    (-3.572, 0.03, None),
    (2.282, 0.637, 1.5444),
    (4.772, 0.177, None),  # 5
    (0.0, 0.4, None),  # 6: stop
    (-53.996, 0.714, 1.5444),
    (-5.046, 0.262, None),
    (-5.141, 0.594, 1.67),
    (-19.384, 0.356, None),  # 10
    (-4.143, 0.85, 1.5661),
    (-45.363, 0.031, None),
    (2.501, 0.931, 1.5346),
    (-2.817, 0.306, None),
    (6.687, 0.55, 1.5346),  # 15
    (1.238, 0.6, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.521, None),  # 18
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
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
lens = build(ROWS, angle=45.25)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
