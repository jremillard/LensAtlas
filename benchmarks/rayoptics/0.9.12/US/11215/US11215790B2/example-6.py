"""Zoom lens, 12 elements, 1 to 3.353 mm, f/1.85 to 2.82. RayOptics 0.9.12.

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
    1: (0.541973, 0.0459, 1.9704, 0.2358, 0.5277, 0.2535),
    2: (0.743995, 0.5102, 0.8173, 0.766, 0.75, 0.1168),
    3: (1.19054, 1.5361, 0.2755, 1.0747, 0.7653, 0.1833),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0039922, -0.004414, 0.00059089, 0.0),
    5: (0.0, -0.005858, -0.017876, 0.041541, -0.079696),
    11: (0.0, -0.014027, 0.0086442, 0.0, 0.0),
    12: (0.0, 0.057779, 0.0077172, 0.0, 0.0),
    20: (0.0, 0.076285, -0.032205, -0.023999, 0.0),
    21: (0.0, 0.025897, 0.00061646, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (3.2901, 0.0882, 1.94595),  # 1
        (2.6402, 0.3916, 1.72916),
        (21.1939, d3, None),
        (15.4456, 0.0882, 1.77377),
        (0.9837, 0.5681, None),  # 5
        (-2.2701, 0.0552, 1.6968),
        (7.0401, 0.0165, None),
        (2.6497, 0.182, 2.00272),
        (14.405, d9, None),
        (0.0, 0.1103, None),  # 10
        (1.5449, 0.342, 1.7433),
        (-28.5524, 0.2482, None),
        (1.6489, 0.0662, 1.78472),
        (1.2161, 0.1103, None),
        (2.5754, 0.0662, 1.84666),  # 15
        (1.1765, 0.4081, 1.59319),
        (-2.1185, 0.1324, None),
        (0.0, d18, None),
        (11.1739, 0.0552, 1.58313),
        (1.4562, d20, None),  # 20
        (4.519, 0.342, 1.7725),
        (-4.4457, d22, None),
        (3.356, 0.0882, 1.62299),
        (2.857, 0.3329, None),
        (0.0, 0.0518, 1.5168),  # 25
        (0.0, 0.1448, None),
        (0.0, 0.0772, 1.5168),
        (0.0, 0.1412, None),  # 28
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
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
lens = build(table, epd=epd, angle=42.6767)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 24, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[23:-1])
print(json.dumps(out))
