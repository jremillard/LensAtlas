"""Zoom lens, 10 elements, 18.003 to 55.989 mm, f/3.55 to 4.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # entrance pupil diameter, d3, d8, d14, d16, d18, d20
    1: (5.07127, 0.723, 15.564, 5.68, 4.117, 12.0, 0.99803),
    2: (7.9385, 6.78, 5.395, 4.463, 5.334, 20.502, 0.992659),
    3: (12.3053, 24.395, 1.5, 7.797, 2.0, 27.392, 0.985569),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 2.19144e-05, 5.65984e-07, 4.44506e-09),
    11: (0.0, 0.000129414, 1.03284e-06, 4.14428e-09),
    15: (0.0, -0.000175687, -3.31203e-08, -1.28446e-08),
    16: (0.0, -0.000133265, 7.419e-08, -8.73663e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (56.021, 2.2, 1.84666),  # 1
        (35.177, 5.817, 1.7725),
        (322.567, d3, None),
        (37.447, 1.2, 1.90366),
        (13.054, 9.095, None),  # 5
        (-17.897, 0.8, 1.48749),
        (23.009, 2.412, 1.84666),
        (-5284.098, d8, None),
        (0.0, 1.0, None),
        (14.1, 2.647, 1.58313),  # 10
        (166.87, 0.806, None),
        (66.419, 1.0, 1.72342),
        (11.739, 10.724, 1.497),
        (-13.942, d14, None),
        (-23.916, 2.217, 1.4971),  # 15
        (-17.177, d16, None),
        (-14.128, 1.0, 1.90366),
        (-33.139, d18, None),
        (0.0, 3.0, 1.5168),
        (0.0, d20, None),  # 20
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
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=38.265)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
