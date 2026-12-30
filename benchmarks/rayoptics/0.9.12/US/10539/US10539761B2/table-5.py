"""Miniature camera lens, 6 elements, 3.944 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 1.87818

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-3.6013, -0.058071, -0.027901, 0.020114, -0.11165, 0.23304, -0.21075, 0.071677),
    3: (-5.3397, -0.026958, 0.0097605, -0.22885, 0.39333, -0.364, 0.16332, -0.02493),
    4: (-6.7653, 0.1022, 0.015532, -0.11528, 0.17861, -0.070709, -0.019642, 0.0067543),
    5: (-167.12, -0.017084, 0.015963, 0.12328, -0.19666, 0.31382, -0.24952, 0.056671),
    6: (104.52, -0.18995, -0.01213, 0.088866, -0.026016, -0.022901, 0.027857, -0.015849),
    7: (30.429, -0.15515, 0.0138, 0.02118, 0.0030175, 0.00062626, -0.0050195, 0.0016893),
    8: (2.146, 0.087811, -0.062101, 0.011663, 0.0087371, -0.0014881, -0.0035971, 0.0018338),
    9: (-4.0473, -0.071177, 0.020484, -0.0049132, -0.001641, -0.00052078, 7.1492e-07, 0.0001584),
    10: (1.8005, -0.049232, 0.0058862, -0.0033241, -0.00069246, 0.0001419, 5.5517e-05, -1.228e-05),
    11: (17.881, 0.00438, -0.0099861, 0.00024234, 0.00019875, 2.9567e-05, 3.7355e-06, 5.5556e-07),
    12: (-1.008, -0.03989, 0.010064, 0.0013374, -8.9308e-05, -3.1641e-05, -3.4969e-06, 7.8767e-07),
    13: (-17.737, -0.052056, 0.015052, -0.0016423, -2.9239e-05, 1.0395e-05, 9.2781e-07, -1.3474e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8521, 0.03, 1.7618),  # 1
    (0.0, 0.2, 1.7618),  # 2: stop
    (1.891, 0.026, None),
    (1.7991, 0.537, 1.5917),
    (-14.4315, 0.71, None),  # 5
    (-17.2841, 0.326, 1.6713),
    (9.1786, 0.337, None),
    (-2.6016, 0.55, 1.5449),
    (-1.7295, 0.03, None),
    (3.3878, 0.612, 1.5352),  # 10
    (-9.6253, 0.746, None),
    (-1.9211, 0.23, 1.5352),
    (4.1161, 0.159, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.5, None),  # 15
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
lens = build(ROWS, angle=37.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
