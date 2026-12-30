"""Wide-angle lens, 5 elements, 1.758 mm, f/2.31. RayOptics 0.9.12.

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
EPD = 0.761039

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-95.354, 0.63937, -1.3484, 6.8717, -30.421, 87.664, -154.66, 161.47, -91.94, 21.967),
    3: (10.168, 1.1689, -6.781, 71.708, -403.87, 805.84, 2677.5, -17855.0, 35717.0, -25618.0),
    5: (-9.8643, 0.493, -29.779, 814.83, -13446.0, 138050.0, -895920.0, 3583500.0, -8092000.0, 7912300.0),
    6: (-0.96775, -0.51095, -1.2642, 51.412, -748.78, 5702.0, -25516.0, 67135.0, -96299.0, 57987.0),
    7: (4.1093, -0.43103, -0.56752, -7.079, 94.055, -460.03, 1192.5, -1733.3, 1318.4, -401.54),
    8: (-9.1867, 0.21047, -2.8254, 9.6101, -13.478, -4.3034, 42.712, -61.814, 39.621, -9.8614),
    9: (-43.544, 0.24549, -0.2319, -3.0298, 12.896, -19.244, 7.1129, 11.599, -13.431, 4.1635),
    10: (-0.94902, 0.68079, -0.094474, -5.7266, 20.776, -37.72, 39.98, -24.193, 7.4674, -0.85878),
    11: (-72.192, 0.37437, -1.5458, 1.9655, -0.56871, -1.4397, 1.9418, -1.0779, 0.28969, -0.030808),
    12: (-6.1137, 0.022724, -0.44406, 0.76607, -0.71478, 0.41012, -0.14913, 0.033625, -0.0043013, 0.00023891),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.643, None),  # 1
    (12.191, 0.26, 1.5444),
    (2.278, 0.383, None),
    (0.0, 0.015, None),  # 4: stop
    (4.503, 0.494, 1.5444),  # 5
    (-1.644, 0.229, None),
    (2.745, 0.203, 1.67),
    (2.192, 0.178, None),
    (-2.625, 0.709, 1.5444),
    (-0.636, 0.047, None),  # 10
    (2.041, 0.493, 1.67),
    (0.658, 0.499, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.271, None),  # 14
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
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
lens = build(ROWS, angle=55.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
