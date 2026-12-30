"""Zoom lens, 7 elements, 4.81 to 16.5 mm, f/2.85 to 5.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # entrance pupil diameter, d4, d12, d16
    1: (1.2025, 15.99238, 4.57204, 0.524968),
    2: (2.2, 7.01473, 9.5495, 0.524888),
    3: (4.125, 1.96414, 19.15514, 0.524594),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.85, 0.00023056, 6.0829e-06, -2.2169e-07, 2.8008e-09),
    3: (0.6183, 3.4632e-05, 0.0, 0.0, 0.0),
    6: (-0.5078, -5.7469e-05, 0.0, 0.0, 0.0),
    13: (1.9326, -0.00012678, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (61.3209, 1.1, 1.8208),  # 1
        (4.8836, 2.65, None),
        (11.6093, 1.75, 1.9068),
        (28.8813, d4, None),
        (0.0, 0.4, None),  # 5
        (5.6241, 1.75, 1.76802),
        (-208.7299, 0.35, None),
        (14.021, 1.55, 1.755),
        (-10.7163, 0.6, 1.90366),
        (4.2526, 0.7, None),  # 10
        (10.3293, 1.3, 1.57957),
        (-22.9794, d12, None),
        (13.5832, 1.7, 1.49782),
        (-91.904, 3.40584, None),
        (0.0, 0.5, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
lens = build(table, epd=epd, angle=38.7)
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
