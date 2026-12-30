"""Zoom lens, 7 elements, 3.98 to 23.02 mm, f/2.49 to 6.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d10, d12, d14
    1: (1.59839, 16.12, 1.89, 2.0, 3.64),
    2: (2.69059, 4.29, 4.73, 7.26, 3.24),
    3: (3.45127, 0.5, 10.81, 10.9, 0.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.85469e-05, -7.75018e-06, 1.11878e-07, -4.81268e-10),
    2: (-0.742, 0.000477485, -1.4136e-05, -1.36444e-07, 0.0),
    3: (0.0, 0.000282573, 0.0, 0.0, 0.0),
    4: (0.0, -0.000103469, 4.44622e-06, -5.59528e-07, 1.38238e-08),
    6: (-0.387, 0.000199356, -8.98759e-06, 5.09602e-07, 0.0),
    9: (-1.004, -0.000943803, 5.55426e-05, 0.0, 0.0),
    10: (0.0, -0.000468722, 3.65876e-05, -1.55716e-06, 0.0),
    12: (0.0, 0.000798098, -2.02486e-05, 0.0, 0.0),
    14: (0.0, 0.00103338, -2.07608e-05, 6.17717e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-2618.256, 0.3, 1.7432),  # 1
        (4.653, 1.36, None),
        (8.689, 2.27, 1.63493),
        (26.736, d4, None),
        (0.0, 0.1, None),  # 5
        (4.425, 1.96, 1.7432),
        (22.645, 0.3, 1.68893),
        (3.903, 0.47, None),
        (6.532, 1.52, 1.497),
        (-11.296, d10, None),  # 10
        (30.0, 0.5, 1.53071),
        (8.343, d12, None),
        (-40.0, 1.7, 1.53071),
        (-6.63, d14, None),
        (0.0, 0.3, 1.51633),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 18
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
lens = build(table, epd=epd, angle=50.29)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[13:-1])
print(json.dumps(out))
