"""Zoom lens, 12 elements, 18.5 to 53.5 mm, f/3.61 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d3, d11, d23
    1: (5.13034, 1.003, 12.973, 17.339834),
    2: (7.35126, 12.242, 5.166, 26.468904),
    3: (9.31569, 19.287, 1.0, 36.022075),
}


def rows(d3, d11, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (45.608, 1.8, 1.84666),  # 1
        (33.721, 6.519, 1.59319),
        (45648.551, d3, None),
        (45.31, 1.5, 1.85026),
        (11.154, 5.514, None),  # 5
        (-66.392, 1.0, 1.83481),
        (28.177, 0.2, None),
        (19.025, 4.19, 1.84666),
        (-36.189, 0.897, None),
        (-20.633, 1.0, 1.83481),  # 10
        (-125.484, d11, None),
        (-244.725, 1.512, 1.83481),
        (-35.967, 3.717, None),
        (0.0, 2.0, None),
        (11.692, 7.246, 1.49782),  # 15
        (-15.635, 0.8, 1.84666),
        (-55.007, 2.028, None),
        (119.072, 0.8, 1.6968),
        (30.792, 1.886, None),
        (46.232, 7.366, 1.801),  # 20
        (-29.295, 2.129, None),
        (-9.299, 1.0, 1.90265),
        (-17.109, d23, None),  # 23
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
lens = build(table, epd=epd, angle=38.474)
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
