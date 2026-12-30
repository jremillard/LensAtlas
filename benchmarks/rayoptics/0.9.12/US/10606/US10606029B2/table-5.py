"""Miniature camera lens, 6 elements, 4.212 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.91349

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.53519, 0.0013261, -0.004215, -0.035971, -0.0039814, 0.0099057, 0.026469, -0.03128),
    3: (-3.266, -0.14255, 0.11159, -0.030213, -0.035671, 0.011884, 0.011772, -0.020859),
    4: (14.567, -0.15685, 0.18044, -0.048449, -0.016051, 0.0072392, 0.0002918, -0.015631),
    5: (4.7827, -0.044878, 0.08194, -0.04398, 0.012945, -0.018852, 0.050856, -0.045502),
    6: (0.0, -0.053108, -0.011491, -0.015283, -0.022424, 0.022573, -0.024348, 0.016335),
    7: (-3.0273, -0.070742, -0.03322, 0.0014897, 0.0050077, -0.012923, 0.0083446, -0.0023617),
    8: (-51.939, -0.12791, 0.07328, -0.012515, -0.00019589, 0.0022211, -0.0013567, 0.00021413),
    9: (-35.39, -0.12126, 0.059129, -0.0018269, -0.0021811, -0.00025148, 0.00013732, -8.7197e-06),
    10: (-6.1937, -0.049371, 0.0044388, -0.0018838, -0.0011259, 0.00069328, -0.00016737, 9.6953e-06),
    11: (0.0, 0.039931, -0.031939, 0.0089472, -0.0015655, 0.00017646, -1.5666e-05, 9.7135e-07),
    12: (-1.3592, 0.021757, -0.015303, 0.0058793, -0.00098359, 9.0196e-05, -4.2602e-06, 4.3693e-08),
    13: (-181.93, 0.0047514, -0.0081777, 0.0026976, -0.00050747, 5.2832e-05, -2.6913e-06, 5.1617e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.838, 0.2, 1.5439),  # 1
    (0.0, 0.236, 1.5439),  # 2: stop
    (5.328, 0.048, None),
    (4.595, 0.242, 1.6448),
    (2.735, 0.407, None),  # 5
    (8.525, 0.65, 1.5439),
    (-4.964, 0.298, None),
    (-4.36, 0.363, 1.902),
    (-14.344, 0.255, None),
    (2.819, 0.571, 1.713),  # 10
    (62.669, 0.947, None),
    (-1.446, 0.245, 1.5352),
    (-28.626, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.179, None),  # 15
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
lens = build(ROWS, angle=42.695)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
