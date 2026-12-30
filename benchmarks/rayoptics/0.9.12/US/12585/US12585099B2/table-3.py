"""Microscope objective, 12 elements, 6.57 mm, f/1.119. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 5.87131

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -53.475, None),  # 1
    (105.919, 1.0, 1.755),
    (8.942, 0.0, None),
    (8.942, 13.561, 1.9229),
    (7.397, 20.855, None),  # 5
    (48.946, 5.585, 1.5691),
    (-20.204, 0.0, None),
    (-20.204, 1.045, 1.713),
    (23.619, 11.429, None),
    (0.0, -11.429, None),  # 10: stop
    (23.619, 11.429, 1.5503),
    (-19.013, 2.879, None),
    (111.823, 7.379, 1.437),
    (-42.672, 0.0, None),
    (-42.672, 1.017, 1.7433),  # 15
    (21.831, 0.0, None),
    (21.831, 4.069, 1.437),
    (-41.007, 26.733, None),
    (29.26, 5.812, 1.4378),
    (-29.294, 0.0, None),  # 20
    (-29.294, 7.233, 1.8348),
    (-76.699, 6.953, None),
    (40.292, 2.433, 1.5928),
    (600.375, 0.2, None),
    (18.576, 5.64, 1.6921),  # 25
    (48.665, 15.216, None),  # 26
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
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
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)]))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)]))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)]))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)]))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)]))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)]))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)]))
radius, thickness, index = ROWS[16]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)]))
radius, thickness, index = ROWS[18]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)]))
radius, thickness, index = ROWS[20]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)]))
radius, thickness, index = ROWS[22]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)]))
radius, thickness, index = ROWS[24]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[25][0], 0.0, None)]))
lens = build(ROWS, angle=2.09)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
