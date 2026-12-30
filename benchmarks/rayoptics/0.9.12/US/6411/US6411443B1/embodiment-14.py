"""Zoom lens, 7 elements, 25.8 to 97 mm, f/4.6 to 9.5. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d4, d7, d11, d14
    1: (5.6087, 0.94023, 2.21302, 11.25002, 4.65403),
    2: (7.57576, 8.03156, 6.82114, 5.25611, 20.34403),
    3: (10.2105, 13.8515, 10.36168, 1.37851, 48.97025),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.0539, 0.00013858, -8.0346e-07, 1.6995e-08, -1.0963e-10),
    12: (-1.3032, 6.5513e-05, -6.616e-07, 4.4871e-10, -4.2205e-11),
}  # fmt: skip


def rows(d4, d7, d11, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-26.6127, 1.4986, 1.84666),  # 1
        (-81.1028, 0.0587, None),
        (139.8794, 3.3208, 1.48749),
        (-29.511, d4, None),
        (13.1607, 1.9087, 1.71736),  # 5
        (22.2256, 4.8712, None),
        (0.0, d7, None),
        (-10.243, 2.2655, 1.80518),
        (-16.1242, 0.2483, None),
        (26.839, 3.7722, 1.51633),  # 10
        (-13.3135, d11, None),
        (-10.9326, 0.2775, 1.52288),
        (-12.6856, 1.25, 1.755),
        (-145400.0, d14, None),  # 14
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
lens = build(table, epd=epd, angle=33.07)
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
