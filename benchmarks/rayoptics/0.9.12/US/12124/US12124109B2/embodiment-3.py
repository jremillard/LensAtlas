"""Wide-angle lens, 8 elements, 2.542 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 1.37405

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (200.0, 0.069466, -0.031096, 0.011395, -0.0032052, 0.00065616, -9.3576e-05, 8.7157e-06, -4.738e-07, 1.1364e-08),
    3: (1.0958, 0.080288, -0.022581, -0.0030011, 0.010231, -0.0070767, 0.002761, -0.00065167, 8.6441e-05, -5.2141e-06),
    5: (-0.72688, 0.018802, 0.0045325, -0.01397, 0.082106, -0.21766, 0.32742, -0.28819, 0.13816, -0.028098),
    6: (-39.45, 0.002953, -0.031253, 0.16028, -0.47974, 0.88825, -1.0291, 0.71972, -0.27593, 0.043885),
    7: (15.704, 0.0010659, -0.33667, 1.7304, -5.9073, 13.475, -19.973, 18.465, -9.696, 2.2238),
    8: (8.8917, 0.44731, -3.6168, 10.986, -22.957, 36.045, -41.168, 31.455, -14.14, 2.8113),
    9: (200.0, 0.45462, -3.1069, 8.3208, -18.376, 33.047, -42.2, 34.189, -15.573, 3.0338),
    10: (-200.0, -0.8921, 4.344, -15.217, 32.825, -45.385, 40.471, -22.616, 7.2427, -1.0218),
    11: (-17.336, -0.95017, 3.6547, -11.193, 23.377, -32.591, 29.732, -17.159, 5.7294, -0.85339),
    12: (4.4121, -0.21936, 0.079868, 0.15231, -0.25655, 0.10534, 0.057055, -0.070846, 0.025421, -0.0032494),
    13: (-35.92, 0.0066312, -0.62875, 1.4853, -1.9021, 1.5433, -0.80391, 0.25953, -0.047193, 0.0036962),
    14: (-187.96, 0.038814, -0.31453, 0.41872, -0.34913, 0.19082, -0.071467, 0.019435, -0.0038035, 0.00039845),
    15: (200.0, 0.086941, -0.039146, -0.077992, 0.13009, -0.098168, 0.041798, -0.010353, 0.0014214, -8.5604e-05),
    16: (-4.7133, -0.0011627, 0.076255, -0.13045, 0.11389, -0.059595, 0.018478, -0.0032374, 0.00028965, -1.0029e-05),
    17: (84.311, 0.036502, -0.11163, 0.07518, -0.029469, 0.0075674, -0.0012267, 0.0001112, -3.9801e-06, -4.309e-08),
    18: (-7.1705, -0.011961, -0.017544, 0.013599, -0.0057897, 0.001629, -0.00030211, 3.5104e-05, -2.2985e-06, 6.4408e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -3.093, None),  # 1
    (117.245, 0.403, 1.5444),
    (2.905, 2.69, None),
    (0.0, -0.315, None),  # 4: stop
    (1.84, 0.516, 1.5444),  # 5
    (23.809, 0.714, None),
    (-4.267, 0.27, 1.5444),
    (-4.342, 0.023, None),
    (-43.267, 0.27, 1.5444),
    (-54.495, 0.051, None),  # 10
    (4.551, 0.25, 1.661),
    (3.634, 0.085, None),
    (5.101, 0.547, 1.5444),
    (7.362, 0.381, None),
    (-492.053, 0.94, 1.5444),  # 15
    (-0.981, 0.05, None),
    (21.691, 0.732, 1.6449),
    (1.068, 0.649, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.32, None),  # 20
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
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[16]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)], first=17))
lens = build(ROWS, angle=50.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
