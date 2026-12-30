"""Zoom lens, 11 elements, 1 to 3.354 mm, f/1.86 to 2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # entrance pupil diameter, d3, d9, d18, d20, d22
    1: (0.538396, 0.0477, 1.9831, 0.2116, 0.5934, 0.6042),
    2: (0.743151, 0.5288, 0.8163, 0.7499, 0.7659, 0.4874),
    3: (1.18901, 1.5595, 0.279, 1.0551, 0.7792, 0.5562),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.010277, -0.0013472, 0.0018041, 0.0),
    5: (0.0, -0.035627, -0.039762, -0.0028089, -0.10271),
    11: (0.0, -0.022811, 0.0026608, 0.0, 0.0),
    12: (0.0, 0.054839, 0.0016759, 0.0, 0.0),
    20: (0.0, 0.054875, -0.034, -0.006007, 0.0),
    21: (0.0, 0.016561, 0.0049596, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (3.3875, 0.0883, 1.94595),  # 1
        (2.5073, 0.3917, 1.804),
        (15.3256, d3, None),
        (10.4377, 0.0883, 1.77377),
        (0.9368, 0.5682, None),  # 5
        (-2.0103, 0.0552, 1.6968),
        (11.741, 0.0165, None),
        (2.8956, 0.182, 2.00272),
        (32.9378, d9, None),
        (0.0, 0.1103, None),  # 10
        (1.428, 0.342, 1.7433),
        (-20.4848, 0.2482, None),
        (2.0754, 0.0662, 1.78472),
        (1.178, 0.1048, None),
        (2.0894, 0.0662, 1.84666),  # 15
        (1.1635, 0.4082, 1.59319),
        (-2.2213, 0.1324, None),
        (0.0, d18, None),
        (11.8729, 0.0552, 1.58313),
        (1.4678, d20, None),  # 20
        (3.9352, 0.342, 1.7725),
        (-5.2116, d22, None),
        (0.0, 0.0519, 1.5168),
        (0.0, 0.1449, None),
        (0.0, 0.0772, 1.5168),  # 25
        (0.0, 0.141, None),  # 26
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
lens = build(table, epd=epd, angle=42.6685)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
