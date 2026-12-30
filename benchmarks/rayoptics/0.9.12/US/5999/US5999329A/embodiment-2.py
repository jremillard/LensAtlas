"""Zoom lens, 6 elements, 6.15 to 17.5 mm, f/4.06 to 6.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 7

POSITIONS = {  # entrance pupil diameter, d2, d6, d11
    1: (1.51478, 8.7411, 0.3, 1.7327),
    2: (2.18182, 3.6951, 0.6481, 6.4305),
    3: (2.90216, 1.35, 1.2179, 8.2059),
}


def rows(d2, d6, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-98.6373, 0.8, 1.62286),  # 1
        (5.8183, d2, None),
        (9.942, 1.1, 1.74794),
        (-14.0696, 0.1, None),
        (3.4819, 1.3, 1.48914),  # 5
        (30.2893, d6, None),
        (0.0, 1.0, None),
        (-9.5762, 0.8, 1.85504),
        (2.9353, 1.6, None),
        (20.7127, 1.5, 1.51872),  # 10
        (-6.1187, d11, None),
        (202.5966, 1.9, 1.65223),
        (-8.0173, 0.5, None),
        (0.0, 3.05, 1.51872),
        (0.0, 1.0, None),  # 15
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
lens = build(table, epd=epd, angle=26.86)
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
