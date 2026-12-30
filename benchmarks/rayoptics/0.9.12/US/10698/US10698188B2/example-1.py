"""Zoom lens, 12 elements, 28.5 to 78.9 mm, f/3.6 to 5.6. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d18, d22
    1: (7.91667, 1.5, 22.13, 4.0, 5.0, 20.94),
    2: (9.84, 17.68, 10.0, 5.3, 3.7, 31.53),
    3: (14.0893, 33.08, 2.5, 6.0, 3.0, 42.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.2707e-06, -8.695e-09, 2.5144e-11, -2.724e-14),
    22: (0.0, 1.4584e-05, 1.5501e-08, 3.0916e-11, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d18, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (69.8451, 1.7, 1.84666),  # 1
        (49.2913, 6.13, 1.6968),
        (330.0, d3, None),
        (79.1, 1.35, 1.755),
        (16.5989, 7.79, None),  # 5
        (-50.9281, 1.3, 1.72916),
        (109.884, 0.1, None),
        (30.8619, 3.36, 1.84666),
        (104.8439, d9, None),
        (123.7807, 2.52, 1.5186),  # 10
        (-38.2947, d11, None),
        (0.0, 0.5, None),
        (16.5221, 4.0, 1.59319),
        (-32.3462, 1.44, 1.84666),
        (221.1481, 4.0, None),  # 15
        (-154.6423, 2.69, 1.64769),
        (-14.3173, 1.26, 1.60738),
        (30.5152, d18, None),
        (32.4553, 5.03, 1.48749),
        (-26.6257, 3.96, None),  # 20
        (-12.7834, 1.5, 1.7725),
        (-26.6557, d22, None),
        (0.0, 2.0, 1.5168),
        (0.0, 0.1, None),  # 24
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
lens = build(table, epd=epd, angle=38.2)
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
