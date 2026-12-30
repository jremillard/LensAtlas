"""Wide-angle lens, 7 elements, 7.003 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 4.24424

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (2.1903, 0.0063257, -0.00098208, 0.00010373, -6.4862e-06, 2.0725e-07, -1.8694e-09, -3.3106e-11),
    3: (-1.4695, 0.006588, -0.00068562, -2.3205e-05, 2.0334e-05, -2.7899e-06, 1.689e-07, -3.947e-09),
    13: (-9.3975, 0.0012339, -8.3264e-05, 4.7342e-06, -2.5647e-07, 7.717e-09, -1.2496e-10, 1.0693e-12),
    14: (-3.0514, 0.0018348, -1.9236e-05, -3.5781e-06, 1.9387e-07, -6.0264e-09, 1.1212e-10, -8.2573e-13),
    15: (-1.7056, -0.0067283, 0.00061334, -3.8976e-05, 1.5488e-06, -4.128e-08, 6.7862e-10, -5.3004e-12),
    16: (-3.2312, -0.0051016, 0.00048689, -3.3914e-05, 1.3876e-06, -3.5274e-08, 5.2358e-10, -3.6088e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -5.238, None),  # 1
    (-12.177, 0.459, 1.7738),
    (12.175, 2.139, None),
    (-5.734, 3.283, 1.497),
    (-7.091, -0.643, None),  # 5
    (0.0, 0.693, None),  # 6: stop
    (12.423, 2.303, 1.6131),
    (-24.747, 4.5, None),
    (8.445, 7.477, 1.497),
    (-7.0, 0.0, None),  # 10
    (-7.0, 0.36, 1.7283),
    (19.0, 0.056, None),
    (11.24, 3.921, 1.5831),
    (-10.524, 0.8, None),
    (4.084, 0.655, 1.8514),  # 15
    (3.309, 2.754, None),
    (0.0, 0.9, 1.5168),
    (0.0, 0.949, None),  # 18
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
lens = build(ROWS, angle=49.44)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
