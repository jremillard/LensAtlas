"""Zoom lens, 10 elements, 3.4068 to 17.187 mm, f/2.0626 to 5.59286. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d6, d17, d19
    1: (1.6517, 24.101, 2.6591, 5.067475),
    2: (2.44268, 7.6281, 9.9419, 5.244166),
    3: (3.07303, 0.5008, 26.8802, 5.001935),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.81915, 0.000346941, -1.05286e-05, 1.98691e-07, -1.39198e-09),
    4: (0.0, 0.000147872, -1.59511e-05, 3.38338e-07, -3.56802e-09),
    9: (0.0, -0.000254018, -7.77061e-06, -3.05015e-07, 4.38948e-09),
    14: (0.0, 0.00553123, -0.000172108, 2.25238e-06, -1.2678e-07),
    15: (0.0, 0.00519401, -0.000140377, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (27.513, 0.4, 1.883),  # 1
        (8.818, 3.801, None),
        (62.561, 0.5, 1.854),
        (8.657, 2.659, None),
        (16.091, 3.419, 1.9858),  # 5
        (57.748, d6, None),
        (6.867, 2.404, 1.65547),
        (112.14, 0.15, None),
        (7.282, 2.17, 1.76801),
        (-12.164, 0.008, 1.56732),  # 10
        (-12.164, 0.3, 1.91084),
        (4.789, 1.571, None),
        (0.0, 1.338, None),
        (-7.859, 0.4, 1.68893),
        (-11.85, 0.1, None),  # 15
        (10.506, 1.425, 1.4948),
        (-17.732, d17, None),
        (10.237, 1.5, 1.487),
        (47.865, d19, None),  # 19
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
lens = build(table, epd=epd, angle=51.62)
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
