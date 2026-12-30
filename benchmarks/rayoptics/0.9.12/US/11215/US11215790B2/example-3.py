"""Zoom lens, 12 elements, 1 to 3.366 mm, f/1.88 to 2.88. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d9, d19, d21, d23
    1: (0.53091, 0.0442, 1.8532, 0.2209, 0.5383, 0.7124),
    2: (0.65316, 0.5122, 0.7122, 0.7684, 0.7, 0.5893),
    3: (1.16669, 1.5303, 0.1802, 0.9886, 0.8178, 0.7259),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.0052858, -0.0176, 0.01825, -0.0057364),
    5: (0.0, -0.012357, -0.018167, -0.064645, 0.024629),
    11: (0.0, -0.028836, 0.012255, 0.0041574, 0.0),
    12: (0.0, 0.037458, 0.018284, 0.0, 0.0),
    20: (0.0, -0.052731, 0.14672, 0.0, 0.0),
    21: (0.0, 0.0086032, 0.093057, -0.019129, 0.0),
    22: (0.0, 0.02139, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d19, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (3.262, 0.0773, 1.94595),  # 1
        (2.6152, 0.4004, 1.72916),
        (19.259, d3, None),
        (9.3069, 0.0884, 1.77377),
        (0.954, 0.5578, None),  # 5
        (-2.573, 0.0552, 1.72916),
        (8.1048, 0.0166, None),
        (2.3225, 0.1822, 1.94595),
        (7.9296, d9, None),
        (0.0, 0.2209, None),  # 10
        (1.4456, 0.3313, 1.7433),
        (-10.45, 0.0387, None),
        (1.5349, 0.2761, 1.497),
        (-18.3425, 0.0663, 1.6727),
        (1.0028, 0.1546, None),  # 15
        (3.2294, 0.0552, 1.86074),
        (1.5988, 0.2761, 1.6968),
        (-2.4672, 0.0, None),
        (0.0, d19, None),
        (25.8254, 0.0552, 1.58913),  # 20
        (1.7391, d21, None),
        (3.7316, 0.3313, 1.6935),
        (-4.7609, d23, None),
        (0.0, 0.0519, 1.5168),
        (0.0, 0.0898, None),  # 25
        (0.0, 0.0773, 1.5168),
        (0.0, 0.141, None),  # 27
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
lens = build(table, epd=epd, angle=43.1668)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[22:-1])
print(json.dumps(out))
