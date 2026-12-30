"""Wide-angle lens, 5 elements, 3.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.743089

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.5329, -0.031461, 0.62191, -5.8479, 33.199, -117.23, 259.07, -348.25, 260.08, -83.102),
    3: (-67.8417, 0.19245, -0.38999, -0.64027, 14.954, -93.745, 314.11, -604.14, 623.2, -268.58),
    4: (39.6268, -0.21945, 0.089703, -2.9893, 24.536, -117.03, 324.17, -526.64, 461.63, -171.16),
    5: (79.6637, -0.013835, -1.4291, 7.3427, -23.093, 47.066, -60.288, 46.683, -20.091, 3.7605),
    6: (99.0, 0.12637, -1.7406, 7.4193, -20.513, 37.355, -42.868, 29.704, -11.361, 1.8453),
    7: (0.8019, 0.059016, -0.58087, 0.40162, 0.51855, -1.0927, 0.7135, -0.15879, 0.0, 0.0),
    8: (9.3459, 0.16915, -0.26477, -0.91663, 2.5985, -2.6114, 1.2674, -0.25628, -0.0098423, 0.0084397),
    9: (-3.9959, -0.00012094, 0.18637, -0.92169, 1.5468, -1.242, 0.55358, -0.14195, 0.019783, -0.0011716),
    10: (-0.0698, 0.24561, -0.93615, 1.684, -1.7554, 1.1276, -0.44706, 0.10665, -0.014081, 0.00079432),
    11: (-2.5417, -0.3066, 0.28577, -0.18491, 0.082619, -0.025807, 0.0055585, -0.00078538, 6.5123e-05, -2.3858e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4056, 0.1827, 1.55),  # 1
    (0.0, 0.246, 1.55),  # 2: stop
    (3.5973, 0.3787, None),
    (-5.6493, 0.24, 1.67),
    (28.6692, 0.0663, None),  # 5
    (0.0, 0.71, 1.55),
    (-2.378, 0.1906, None),
    (-4.5722, 0.4697, 1.55),
    (-0.9578, 0.3696, None),
    (-1.8136, 0.3398, 1.55),  # 10
    (1.3753, 0.3938, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3594, None),  # 13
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
lens = build(ROWS, angle=45.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
