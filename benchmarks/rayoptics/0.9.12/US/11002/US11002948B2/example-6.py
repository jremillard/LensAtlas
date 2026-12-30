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

POSITIONS = {  # entrance pupil diameter, d7, d8, d17, d19
    1: (0.529101, 3.2761, 0.6377, 0.2899, 0.9276),
    2: (0.678112, 1.6824, 0.2609, 0.6096, 1.2823),
    3: (0.90625, 0.2754, 0.2609, 1.1989, 1.736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.9806, 0.0233722, 0.00381451, -6.76763e-05, 0.000448974),
    5: (0.0, 0.00724689, 0.000457198, 7.90953e-05, 0.0),
    9: (0.0, -0.00998395, 0.000395148, -9.50475e-06, 0.0),
    10: (0.0, 0.0249002, -0.00257958, 0.000560638, 0.0),
    16: (0.0, 0.00997605, 0.0111669, 0.0, 0.0),
    18: (0.0, -0.241407, 0.243184, -0.121077, 0.0),
    19: (0.0, -0.290349, 0.252226, -0.144635, -0.00238312),
}  # fmt: skip


def rows(d7, d8, d17, d19):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (6.6433, 0.2029, 1.6935),  # 1
        (1.3035, 1.2899, None),
        (-3.9937, 0.1304, 1.603),
        (4.3093, 0.2899, 1.7433),
        (12.5586, 0.029, None),  # 5
        (3.7196, 0.2899, 2.000694),
        (8.312, d7, None),
        (0.0, d8, None),
        (1.9251, 0.5507, 1.7433),
        (-6.1015, 0.0378, None),  # 10
        (4.285, 0.3768, 1.497),
        (-5.571, 0.1014, 1.737999),
        (1.6533, 0.3601, None),
        (2.9944, 0.1014, 1.737999),
        (1.8979, 0.5072, 1.497103),  # 15
        (-2.2522, 0.0, None),
        (0.0, d17, None),
        (2.7913, 0.1739, 1.6935),
        (1.3004, d19, None),
        (3.0321, 0.6812, 1.72916),  # 20
        (-16.5003, 0.2958, None),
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
