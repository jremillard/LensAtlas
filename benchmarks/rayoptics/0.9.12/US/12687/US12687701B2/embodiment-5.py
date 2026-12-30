"""Wide-angle lens, 7 elements, 5.675 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 3.43939

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (5.6698, 0.0064659, -0.00094668, 9.1422e-05, -5.6693e-06, 2.0972e-07, -4.004e-09, 2.734e-11),
    3: (-7.3809, 0.010869, -0.00068429, -4.5316e-05, 2.2737e-05, -2.9082e-06, 1.7348e-07, -4.1382e-09),
    13: (4.1397, 0.0015291, -9.6824e-05, 7.0373e-06, -3.0574e-07, 8.4299e-09, -1.4736e-10, 1.1642e-12),
    14: (-4.8815, 0.00072136, -1.4165e-05, -1.2791e-06, 2.3763e-07, -1.2215e-08, 2.1304e-10, -4.8378e-13),
    15: (0.89244, -0.0068073, 0.0006186, -4.5687e-05, 2.4238e-06, -7.7822e-08, 1.0452e-09, 1.0308e-12),
    16: (-7.0584, -0.0039637, 0.00052172, -3.7358e-05, 1.7589e-06, -2.9893e-08, -7.5326e-10, 2.8962e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -7.421, None),  # 1
    (-16.261, 0.76, 1.7738),
    (6.87, 1.971, None),
    (-13.315, 4.871, 1.497),
    (-10.891, -0.181, None),  # 5
    (0.0, 0.219, None),  # 6: stop
    (26.516, 1.345, 1.6131),
    (-8.902, 3.955, None),
    (10.841, 3.61, 1.5101),
    (-7.0, 0.0, None),  # 10
    (-7.0, 0.137, 1.7283),
    (19.0, 0.168, None),
    (18.974, 2.566, 1.5831),
    (-4.872, 0.11, None),
    (9.092, 1.294, 1.8514),  # 15
    (4.35, 3.35, None),
    (0.0, 0.9, 1.5168),
    (0.0, 1.574, None),  # 18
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
lens = build(ROWS, angle=56.13)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
