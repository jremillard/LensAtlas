"""Wide-angle lens, 7 elements, 4.668 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 2.52324

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (1.0014, 0.032915, -0.0084577, 0.0060591, -0.0025281, 0.00066179, -0.00010798, 1.0333e-05, -4.9187e-07, 5.5635e-09),
    3: (0.51563, 0.068144, -0.031917, 0.027531, -0.017567, 0.0082638, -0.0027097, 0.00057904, -7.172e-05, 3.8563e-06),
    4: (0.35061, -0.014235, 0.0077285, -0.007737, 0.0090387, -0.0059865, 0.0011536, 0.00077824, -0.00047974, 7.7291e-05),
    5: (-1.4325, -0.068033, 0.077557, -0.11778, 0.16559, -0.16945, 0.11556, -0.049556, 0.012121, -0.0012931),
    7: (90.103, -0.018878, -0.016457, 0.039788, -0.077187, 0.092401, -0.070353, 0.032113, -0.0080159, 0.00082756),
    8: (-6.9736, -0.048092, -0.016757, 0.034064, -0.04528, 0.041589, -0.025473, 0.0094767, -0.0019244, 0.00016197),
    9: (3.3747, -0.07831, 0.022591, -0.076027, 0.1111, -0.076659, 0.027061, -0.0042429, 4.6283e-05, 4.1913e-05),
    10: (-150.0, -0.039693, 0.042359, -0.072724, 0.066453, -0.035226, 0.011234, -0.0021173, 0.00021638, -9.1441e-06),
    11: (-0.8715, 0.022355, 0.05367, -0.074394, 0.048367, -0.019074, 0.0047475, -0.00072485, 6.1703e-05, -2.2319e-06),
    12: (-150.0, -0.14175, 0.10665, -0.063602, 0.028458, -0.008943, 0.0018986, -0.00025539, 1.9407e-05, -6.2938e-07),
    13: (-10.402, 0.029673, -0.0069051, -0.0041538, 0.0024299, -0.00062443, 9.2417e-05, -7.9007e-06, 3.4623e-07, -5.4793e-09),
    14: (1.2652, 0.13778, -0.063219, 0.016509, -0.0029157, 0.00035286, -2.8633e-05, 1.4873e-06, -4.4685e-08, 5.8949e-10),
    15: (-2.5126, -0.077614, 0.0097976, 0.00041441, -0.00039243, 7.7576e-05, -8.2399e-06, 5.0105e-07, -1.6404e-08, 2.2459e-10),
    16: (-2.7989, -0.052625, 0.013072, -0.002274, 0.00025138, -1.6914e-05, 6.5981e-07, -1.3383e-08, 1.0419e-10, -1.5758e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.116, None),  # 1
    (-4.263, 0.38, 1.5444),
    (-3.144, 0.03, None),
    (2.644, 0.5, 1.5444),
    (3.117, 0.206, None),  # 5
    (0.0, 0.362, None),  # 6: stop
    (14.037, 0.877, 1.5444),
    (-5.071, 0.373, None),
    (-4.439, 0.439, 1.67),
    (-11.27, 0.3, None),  # 10
    (-4.31, 0.784, 1.5661),
    (-47.199, 0.03, None),
    (2.318, 0.848, 1.5346),
    (-12.616, 0.672, None),
    (2.374, 0.55, 1.5346),  # 15
    (1.226, 0.6, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.34, None),  # 18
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
lens = build(ROWS, angle=46.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
