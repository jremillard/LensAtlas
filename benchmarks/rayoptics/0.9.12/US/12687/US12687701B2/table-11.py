"""Wide-angle lens, 7 elements, 5.965 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 3.61515

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-47.385, 0.0074702, -0.00097146, 9.0745e-05, -5.6103e-06, 2.1114e-07, -4.1976e-09, 3.1864e-11),
    3: (-20.943, 0.011135, -0.00079966, -4.165e-05, 2.3135e-05, -2.9473e-06, 1.7777e-07, -4.0571e-09),
    13: (-80.759, 0.0010367, -8.5443e-05, 5.5987e-06, -1.7741e-07, 4.8118e-09, -4.906e-11, 1.1546e-12),
    14: (-4.2041, 0.0017069, -3.265e-05, -1.1058e-06, 3.2326e-07, -1.0667e-08, 1.6901e-10, 1.4007e-14),
    15: (-0.82112, -0.006896, 0.00052943, -3.653e-05, 1.7793e-06, -4.6268e-08, 5.5543e-10, -2.6612e-12),
    16: (-3.1519, -0.0039913, 0.00040472, -3.0534e-05, 1.476e-06, -3.7311e-08, 3.4195e-10, 2.2186e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -7.108, None),  # 1
    (-23.367, 0.896, 1.7738),
    (12.886, 2.364, None),
    (-5.808, 4.563, 1.497),
    (-7.683, -0.715, None),  # 5
    (0.0, 1.208, None),  # 6: stop
    (11.386, 3.241, 1.6131),
    (-18.807, 1.633, None),
    (10.027, 5.907, 1.497),
    (-7.0, 0.0, None),  # 10
    (-7.0, 0.162, 1.7283),
    (19.0, 0.124, None),
    (24.806, 2.989, 1.5831),
    (-5.547, 0.053, None),
    (4.802, 1.062, 1.8514),  # 15
    (2.929, 2.416, None),
    (0.0, 0.9, 1.5168),
    (0.0, 0.641, None),  # 18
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
lens = build(ROWS, angle=50.85)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
