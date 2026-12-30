"""Zoom lens, 11 elements, 1 to 2.61 mm, f/1.89 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # entrance pupil diameter, d7, d8, d17, d19, d21
    1: (0.529101, 3.3044, 0.5797, 0.2609, 0.6649, 0.6679),
    2: (0.686957, 1.6174, 0.3623, 0.61, 1.0559, 0.6338),
    3: (0.90625, 0.1739, 0.3623, 1.336, 1.3367, 0.6351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.0124, 0.0263398, 0.00272615, 0.00105534, 0.000210649),
    5: (0.0, -0.00706347, -0.00013002, -0.000224125, 0.0),
    9: (0.0, -0.0142932, 0.000443497, 0.00141592, -2.65282e-05),
    10: (0.0, 0.0175793, 0.000581535, 0.00122734, 0.0),
    19: (0.0, 0.0291572, -0.0103727, 0.00302524, 0.0),
}  # fmt: skip


def rows(d7, d8, d17, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (6.2085, 0.2029, 1.7433),  # 1
        (1.3315, 1.2723, None),
        (-3.9249, 0.1159, 1.618),
        (-151.5807, 0.029, None),
        (6.196, 0.1159, 1.58913),  # 5
        (2.4255, 0.4348, 1.85026),
        (13.929, d7, None),
        (0.0, d8, None),
        (1.9675, 0.4928, 1.6935),
        (-6.2356, 0.0399, None),  # 10
        (2.9348, 0.4348, 1.497),
        (-3.4019, 0.087, 1.58144),
        (1.4464, 0.3167, None),
        (4.3273, 0.087, 1.69895),
        (1.6424, 0.4783, 1.497),  # 15
        (-2.3695, 0.0, None),
        (0.0, d17, None),
        (-149.2451, 0.087, 1.622625),
        (2.5464, d19, None),
        (4.6157, 0.5797, 1.618),  # 20
        (-4.1401, d21, None),
        (0.0, 0.0681, 1.5168),
        (0.0, 0.1178, None),
        (0.0, 0.1014, 1.5168),
        (0.0, 0.1855, None),  # 25
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_1"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
lens = build(table, epd=epd, angle=50.0)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_2"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power.
out["bf_3"] = focus(lens) + sum(thickness for _, thickness, _ in table[20:-1])
print(json.dumps(out))
