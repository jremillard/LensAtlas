"""Zoom lens, 14 elements, 18.5399 to 87.3004 mm, f/3.60532 to 5.76901. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # entrance pupil diameter, d4, d10, d19, d23, d25
    1: (5.14237, 1.2101, 24.4044, 3.1, 16.5086, 14.950955),
    2: (7.80988, 14.5172, 11.0972, 7.5654, 12.0435, 14.950631),
    3: (15.1326, 24.6148, 1.0, 13.0748, 6.5339, 14.950708),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.69282e-06, -6.45222e-10, -7.2584e-13, 1.66047e-15),
    7: (0.0, 1.13469e-05, -1.45516e-08, 0.0, 0.0),
    15: (0.0, 5.67011e-05, 1.26088e-07, 0.0, 0.0),
    17: (0.0, -2.30451e-05, 6.87297e-08, 0.0, 0.0),
    25: (0.0, 2.52997e-05, -2.1708e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d19, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (40.5539, 1.2, 1.84666),  # 1
        (25.4897, 7.8281, 1.72916),
        (-1060.1452, 0.1316, 1.5134),
        (-518.5896, d4, None),
        (-129.0751, 0.9, 1.91082),  # 5
        (13.7823, 3.4332, None),
        (-26.1371, 1.2, 1.694),
        (30.867, 0.15, None),
        (24.8393, 2.1546, 1.94595),
        (2103.4699, d10, None),  # 10
        (14.4211, 2.9081, 1.6727),
        (58.1343, 0.2374, None),
        (18.9318, 0.6, 1.90366),
        (8.9748, 3.8344, 1.525),
        (486.0632, 1.6173, None),  # 15
        (0.0, 3.5, None),
        (25.8268, 2.9673, 1.5067),
        (-14.816, 0.5, 1.80518),
        (-22.7077, d19, None),
        (28.9446, 0.6, 1.83481),  # 20
        (11.7335, 1.6106, None),
        (-32.9469, 0.6, 1.618),
        (94.7919, d23, None),
        (21.501, 6.4232, 1.525),
        (-53.4424, d25, None),  # 25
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
lens = build(table, epd=epd, angle=33.5303)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=14.7707)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=6.7396)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
