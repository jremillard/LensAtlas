"""Microscope objective, 12 elements, 6.008 mm, f/2.009. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 2.99054

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -41.127, None),  # 1
    (-1122.641, 4.125, 1.755),
    (5.017, 0.0, None),
    (5.017, 1.008, 1.9229),
    (7.567, 27.273, None),  # 5
    (44.391, 1.808, 1.5691),
    (-38.067, 0.0, None),
    (-38.067, 1.0, 1.713),
    (18.045, 0.0, None),
    (18.045, 5.912, 1.5503),  # 10
    (-19.506, 0.001, None),
    (0.0, 4.843, None),  # 12: stop
    (61.449, 14.0, 1.437),
    (-32.584, 0.0, None),
    (-32.584, 5.469, 1.7433),  # 15
    (24.331, 0.0, None),
    (24.331, 2.907, 1.437),
    (-59.529, 1.041, None),
    (23.844, 2.424, 1.4378),
    (-21.078, 0.0, None),  # 20
    (-21.078, 11.0, 1.8348),
    (-76.742, 4.028, None),
    (96.931, 2.134, 1.5928),
    (-100.968, 1.28, None),
    (17.073, 4.368, 1.6921),  # 25
    (85.232, 14.474, None),  # 26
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
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)]))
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
lens = build(ROWS, angle=2.315)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
