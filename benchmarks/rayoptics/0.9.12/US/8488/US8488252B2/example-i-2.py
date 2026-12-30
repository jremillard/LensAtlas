"""Zoom lens, 8 elements, 4.5752 to 21.9817 mm, f/3.24164 to 5.48053. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d7, d13, d15, d17
    1: (1.41138, 0.5, 14.15, 2.048, 4.9461, 0.503931),
    2: (2.38384, 6.3389, 6.0612, 5.3574, 5.097, 0.481342),
    3: (4.01087, 13.3987, 1.45, 13.2555, 2.5471, 0.485598),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.00635e-05, 2.00336e-08, -3.67849e-10, 2.0957e-12),
    4: (0.0, 0.000219524, -2.78331e-06, 1.69876e-08, -7.33419e-11),
    5: (-3.55559, 0.00264501, -6.55344e-05, 1.99956e-06, -3.03716e-08),
    9: (-0.336052, -0.000256554, -1.09572e-05, 1.81372e-06, 2.49143e-07),
    14: (0.0, 2.98603e-05, 1.32897e-05, -5.35963e-07, 9.83328e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (40.17948, 0.8, 1.84666),  # 1
        (23.56264, 2.9, 1.72916),
        (-78.62613, d3, None),
        (-32.30717, 0.9, 1.85976),
        (5.2224, 1.5766, None),  # 5
        (8.00312, 1.7, 1.94595),
        (16.49725, d7, None),
        (0.0, 0.0, None),
        (4.75256, 2.5, 1.85976),
        (-35.91834, 0.4, 1.84666),  # 10
        (4.16751, 0.6, None),
        (27.28345, 1.7, 1.72916),
        (-10.0604, d13, None),
        (69.06646, 1.8, 1.58913),
        (-16.68187, d15, None),  # 15
        (0.0, 1.0, 1.5168),
        (0.0, d17, None),  # 17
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
lens = build(table, epd=epd, angle=42.9876)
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
