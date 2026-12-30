"""Zoom lens, 14 elements, 17.51 to 82.4491 mm, f/3.60539 to 5.76896. RayOptics 0.9.12.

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
    1: (4.85662, 1.1575, 24.2188, 3.1, 16.1054, 14.950265),
    2: (7.37431, 14.4071, 10.9692, 7.6464, 11.559, 14.949989),
    3: (14.2918, 24.3763, 1.0, 13.712, 5.4934, 14.949506),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.66434e-06, -6.2508e-10, -8.58592e-13, 2.10796e-15),
    7: (0.0, 1.23343e-05, -2.55507e-08, 0.0, 0.0),
    15: (0.0, 5.72394e-05, 1.91936e-07, 0.0, 0.0),
    17: (0.0, -2.70227e-05, 8.68997e-08, 0.0, 0.0),
    25: (0.0, 2.87186e-05, -2.31449e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d19, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (39.4591, 1.2, 1.84666),  # 1
        (25.1058, 8.2243, 1.72916),
        (7500.5295, 0.1352, 1.5134),
        (-1133.5148, d4, None),
        (-209.7024, 0.9, 1.91082),  # 5
        (12.8687, 3.6644, None),
        (-26.1078, 1.2, 1.694),
        (29.7109, 0.15, None),
        (23.6979, 2.1955, 1.94595),
        (542.5245, d10, None),  # 10
        (14.6021, 2.8252, 1.6727),
        (69.3802, 0.3586, None),
        (19.3773, 0.6, 1.90366),
        (9.1314, 3.5207, 1.525),
        (149.3354, 1.6851, None),  # 15
        (0.0, 3.5, None),
        (24.579, 3.0225, 1.5067),
        (-13.4362, 0.5, 1.80518),
        (-20.6145, d19, None),
        (29.2848, 0.6, 1.83481),  # 20
        (11.7465, 1.6042, None),
        (-28.7033, 0.6, 1.618),
        (170.9513, d23, None),
        (21.3244, 6.5515, 1.525),
        (-48.4649, d25, None),  # 25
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
lens = build(table, epd=epd, angle=35.0441)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=15.6249)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=7.1321)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
