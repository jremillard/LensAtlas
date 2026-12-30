"""Wide-angle lens, 6 elements, 3.107 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 1.38705

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-39.645, 0.19272, -0.072851, -0.24866, 1.0074, -1.9602, 2.2525, -1.5559, 0.59791, -0.098177),
    3: (3.6649, 0.29248, -0.36795, 0.48768, 7.6716, -54.308, 167.53, -275.51, 234.39, -81.281),
    5: (0.75602, -0.014232, 0.4581, -3.8374, 19.253, -61.751, 124.28, -151.87, 102.8, -29.509),
    6: (14.554, -0.10945, 0.037176, -0.10541, 0.06248, 0.65755, -1.9388, 2.2972, -1.4083, 0.4551),
    7: (-234.25, -0.35434, 0.47164, -1.3713, 2.6346, -3.4733, 3.3257, -2.2062, 0.83314, -0.093239),
    8: (-91.891, -0.13736, 0.070333, -0.13448, 0.21273, -0.22042, 0.19907, -0.13187, 0.0489, -0.0062666),
    9: (2.9561, -0.18591, 0.45614, -0.63647, 0.58253, -0.33691, 0.11383, -0.017561, -0.00043877, 0.00034034),
    10: (-0.89891, -0.098277, 0.32401, -0.50961, 0.53795, -0.37121, 0.16767, -0.047254, 0.0074332, -0.00049403),
    11: (1.4206, -0.026291, 0.0027221, -0.064482, 0.062079, -0.025395, 0.0029091, 0.00092296, -0.00028467, 2.1126e-05),
    12: (-2.8564, 0.030796, -0.13566, 0.10961, -0.050352, 0.013998, -0.0023085, 0.00020783, -7.905e-06, 5.4273e-09),
    13: (-7.3625, -0.20142, 0.082818, -0.028302, 0.011157, -0.0033878, 0.00063824, -7.0487e-05, 4.209e-06, -1.0532e-07),
    14: (-4.1922, -0.17283, 0.10081, -0.044117, 0.013521, -0.0027213, 0.00034965, -2.7635e-05, 1.2271e-06, -2.3492e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.628, None),  # 1
    (11.978, 0.257, 1.5346),
    (2.064, 0.371, None),
    (0.0, 0.081, None),  # 4: stop
    (2.533, 0.771, 1.5444),  # 5
    (-3.94, 0.302, None),
    (6.154, 0.299, 1.67),
    (2.781, 0.2, None),
    (11.931, 1.084, 1.5444),
    (-1.477, 0.197, None),  # 10
    (4.216, 0.412, 1.67),
    (2.131, 0.401, None),
    (1.259, 0.456, 1.5444),
    (0.807, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.524, None),  # 16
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
lens = build(ROWS, angle=54.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
