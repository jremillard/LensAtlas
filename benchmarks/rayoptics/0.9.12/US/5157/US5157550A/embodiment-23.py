"""Zoom lens, 9 elements, 7 to 21 mm, f/2. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d8, d11, d18
    1: (3.5, 22.761, 3.926, 0.8, 11.791187),
    2: (6.0, 7.905, 9.51, 10.072, 11.791222),
    3: (10.5, 0.8, 2.159, 24.528, 11.791183),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -4.2509e-05, -2.6444e-07, -2.5545e-09),
    15: (0.0, 0.00031173, 9.0524e-06, 1.506e-07),
}  # fmt: skip


def rows(d6, d8, d11, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (49.9638, 1.2084, 1.6968),  # 1
        (11.8087, 3.8, None),
        (-21.1186, 1.2297, 1.6968),
        (-1339.3852, 1.0001, None),
        (-258.5732, 1.8669, 1.80518),  # 5
        (-32.8734, d6, None),
        (38.607, 2.822, 1.72916),
        (-230.6438, d8, None),
        (24.8829, 1.1163, 1.80518),
        (12.2105, 6.0, 1.6968),  # 10
        (-74.563, d11, None),
        (0.0, 2.8, None),
        (-5.3756, 1.3696, 1.72916),
        (-6.2765, 3.7, None),
        (11.3897, 0.8, 1.7847),  # 15
        (5.6137, 0.8, None),
        (8.3643, 2.2, 1.7725),
        (-43.9605, d18, None),  # 18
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
lens = build(table, epd=epd, angle=30.7)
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
