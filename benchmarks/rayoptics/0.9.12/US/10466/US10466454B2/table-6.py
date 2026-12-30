"""Zoom lens, 11 elements, 18.741 to 52.082 mm, f/3.77 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d21
    1: (4.68539, 1.546, 13.592, 3.099, 18.020688),
    2: (8.62389, 11.351, 5.482, 3.099, 29.171334),
    3: (13.0205, 25.19, 2.5, 3.099, 35.05255),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.2661e-06, -3.6941e-08, 1.1775e-10, -9.9812e-14),
    21: (0.0, 2.9052e-05, -1.1997e-08, -6.9828e-10, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (53.5681, 1.6, 1.84666),  # 1
        (37.0346, 5.7211, 1.6968),
        (353.3821, d3, None),
        (45.0, 1.2492, 1.804),
        (12.0, 4.6255, None),  # 5
        (-419.8499, 1.0, 1.804),
        (16.0327, 2.2223, None),
        (17.7685, 3.0523, 1.84666),
        (54.0639, d9, None),
        (30.8461, 2.0203, 1.6968),  # 10
        (1697.1702, d11, None),
        (0.0, 0.5, None),
        (15.5855, 3.7128, 1.5168),
        (-13.3636, 1.0121, 1.7552),
        (-31.5468, 4.5348, None),  # 15
        (52.8796, 1.0, 1.95),
        (26.1372, 4.8969, None),
        (23.6866, 2.7133, 1.54072),
        (-63.5925, 1.9047, None),
        (-10.9032, 1.5, 1.804),  # 20
        (-19.7349, d21, None),  # 21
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
lens = build(table, epd=epd, angle=39.16)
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
