"""Miniature camera lens, 6 elements, 3.413 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 1.89611

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.41204, 0.00251678, -0.0268429, 0.0183114, -0.0186113, 0.0, 0.0),
    3: (22.1246, -0.032684, -0.0215707, 0.000478614, -0.00349623, 0.0, 0.0),
    4: (2.76665, 0.00207547, -0.0308147, -0.00457583, 0.0173189, 0.0, 0.0),
    5: (16.1105, -0.0145149, -0.013928, -0.00161388, 0.00157534, 0.0, 0.0),
    6: (-9.91571, -0.0158152, -0.0122847, 0.00151549, -0.00284623, 0.0, 0.0),
    7: (-4.8333, -0.022713, -0.00161449, -0.0040983, 0.000436895, 0.0, 0.0),
    8: (-34.016, -0.0177864, 0.00102024, 0.000949453, -0.00151114, 0.0, 0.0),
    9: (-24.683, -0.0352892, -0.00693435, -0.000769417, -8.55506e-07, 0.0, 0.0),
    10: (-38.5513, -0.0141572, 0.00785769, -0.00602819, 0.000874003, 0.000416615, -9.47176e-05),
    11: (-4.08105, -0.0339946, 0.0167683, 1.78122e-05, -0.000241133, -6.4581e-05, 1.14775e-05),
    12: (-15.1279, -0.0217514, -0.00198206, 0.0013092, -0.000132874, 3.00444e-06, -8.22279e-09),
    13: (-3.55175, -0.042634, 0.0106661, -0.0021747, 6.76217e-05, 2.79173e-05, -2.40723e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.03695, None),  # 1
    (2.96042, 0.768201, 1.565),
    (-8.04403, 0.614538, None),
    (-2.68469, 0.23, 1.607),
    (11.7397, 0.2, None),  # 5
    (3.0209, 0.242774, 1.607),
    (3.8098, 0.107426, None),
    (4.59701, 0.389017, 1.565),
    (2.77464, 0.152513, None),
    (3.76103, 1.069755, 1.565),  # 10
    (-0.93087, 0.094207, None),
    (1.20521, 0.302415, 1.583),
    (0.51729, 0.8, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.342623, None),  # 15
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
lens = build(ROWS, angle=35.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
