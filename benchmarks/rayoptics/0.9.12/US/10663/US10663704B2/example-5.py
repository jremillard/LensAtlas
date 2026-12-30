"""Zoom lens, 12 elements, 18.5 to 53.29 mm, f/3.27 to 4.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17

POSITIONS = {  # entrance pupil diameter, d3, d9, d11, d22
    1: (5.65749, 0.2, 2.68588, 13.05009, 19.363077),
    2: (7.07311, 0.53995, 2.97437, 4.25341, 32.551371),
    3: (11.4602, 18.55691, 4.4869, 0.2, 38.063892),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -3.13683e-05, -3.13787e-08, -1.62732e-09, 3.6935e-12),
}  # fmt: skip


def rows(d3, d9, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (43.6089, 0.8, 1.846663),  # 1
        (26.7076, 8.7676, 1.804199),
        (168.7089, d3, None),
        (60.1788, 0.8, 1.903658),
        (13.1274, 6.8449, None),  # 5
        (-40.4915, 0.8, 1.739905),
        (22.2763, 0.2, None),
        (20.5255, 3.7229, 1.92286),
        (-63.7521, d9, None),
        (-21.857, 0.8, 1.806099),  # 10
        (-58.888, d11, None),
        (2824.2386, 1.3308, 1.804199),
        (-46.2898, 0.2, None),
        (19.5419, 2.8008, 1.785897),
        (-21.4622, 0.8, 1.846663),  # 15
        (88.8419, 1.0643, None),
        (0.0, 13.9355, None),
        (-164.5357, 5.8435, 1.487496),
        (-10.4013, 0.8, 1.7589),
        (-44.2438, 0.2, None),  # 20
        (42.0115, 2.6551, 1.890489),
        (-765.8628, d22, None),  # 22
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
lens = build(table, epd=epd, angle=41.98)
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
