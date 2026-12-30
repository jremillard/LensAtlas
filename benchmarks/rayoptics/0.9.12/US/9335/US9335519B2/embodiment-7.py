"""Miniature camera lens, 6 elements, 3.42 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 1.425

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (2.49131, 0.00859106, 0.0120367, -0.0125382, 0.00867534, 0.0, 0.0),
    2: (-10.345704, 0.104091, 0.0774499, -0.185107, 0.392295, 0.0, 0.0),
    4: (33.098625, 0.00370761, 0.0173344, -0.108809, 0.199307, 0.0, 0.0),
    5: (-12.410541, -0.116308, -0.0668013, -0.0554356, -0.0476882, 0.0, 0.0),
    6: (-1.131371, -0.167518, -0.082304, -0.0280179, -0.142312, 0.0, 0.0),
    7: (50.0, -0.00907454, -0.0154396, 0.00976584, -0.00724296, 0.0, 0.0),
    8: (-50.0, 0.00243294, -0.0153774, 0.0126876, -0.00789194, 0.0, 0.0),
    9: (-11.057917, -0.0781428, -0.000916372, -0.00132116, -1.98095e-05, 0.0, 0.0),
    10: (31.798924, -0.0377048, 0.00196088, 0.000618678, 0.000171311, 8.79729e-05, -2.37936e-05),
    11: (-3.311421, -0.0428082, 0.0085897, 0.00057944, 3.72054e-05, 7.67068e-07, -4.82594e-06),
    12: (-50.0, -0.0161625, -0.00331467, 0.00131466, -0.000147245, 2.9286e-06, 2.96632e-07),
    13: (-4.057565, -0.0192853, 0.0011962, 0.000157163, -5.87689e-05, 5.87104e-06, -2.20312e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.23432, 0.513199, 1.583),  # 1
    (3.50342, 0.110201, None),
    (0.0, 0.044887, None),
    (23.50347, 0.551374, 1.53),
    (-5.63405, 0.213386, None),  # 5
    (-3.58109, 0.366481, 1.64),
    (-23.3688, 0.087352, None),
    (-6.16082, 1.196161, 1.565),
    (-3.33977, 0.366372, None),
    (-11.5528, 0.781785, 1.565),  # 10
    (-1.04073, 0.05, None),
    (6.05551, 0.742771, 1.565),
    (0.92116, 0.8, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.395191, None),  # 15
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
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
lens = build(ROWS, angle=44.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
