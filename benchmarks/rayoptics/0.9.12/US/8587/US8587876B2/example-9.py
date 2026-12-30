"""Zoom lens, 7 elements, 5.1 to 24.51 mm, f/3.54 to 7.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # entrance pupil diameter, d6, d12, d14
    1: (1.44068, 11.34, 0.98, 3.92),
    2: (1.64394, 6.48, 15.55, 1.44),
    3: (3.48649, 0.35, 33.25, 0.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -0.000239012, 1.88729e-05, -2.01759e-07),
    2: (-1.805, -0.000595052, 2.97371e-05, 7.28981e-08),
    5: (0.0, -6.36678e-06, 1.87173e-05, 1.3976e-07),
    6: (0.0, 2.45735e-05, 1.46922e-05, 3.86559e-07),
    8: (0.0, -0.00016246, -7.89415e-07, 0.0),
    9: (0.0, 0.000391294, 0.0, 0.0),
    14: (0.0, 0.000741995, -2.35232e-06, 0.0),
    15: (0.0, -0.000686825, 1.90452e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-16.43, 1.07, 1.73077),  # 1
        (9.46, 1.79, None),
        (0.0, 7.0, 1.883),
        (0.0, 0.3, None),
        (28.785, 1.76, 1.92286),  # 5
        (-515.445, d6, None),
        (0.0, 0.7, None),
        (6.37, 2.35, 1.4971),
        (-50.186, 0.11, None),
        (5.991, 3.06, 1.55332),  # 10
        (23.958, 0.39, 1.79379),
        (3.829, d12, None),
        (13.268, 2.84, 1.4971),
        (-9.095, d14, None),
        (-20.0, 0.61, 1.5311),  # 15
        (-20.0, 0.35, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 20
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
lens = build(table, epd=epd, angle=39.575)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
