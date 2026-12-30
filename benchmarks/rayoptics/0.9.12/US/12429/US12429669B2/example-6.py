"""Wide-angle lens, 9 elements, 4.4 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.25714

ROWS = [  # radius (0 is flat), thickness, index
    (41.519, 1.5, 1.55032),  # 1
    (8.751, 7.75, None),
    (197.472, 1.2, 2.001),
    (13.163, 14.07, None),
    (0.0, 9.06, 1.60311),  # 5
    (0.0, 1.09, None),
    (-56.756, 1.46, 1.53172),
    (-16.788, 2.0, None),
    (-349.205, 0.5, 1.8515),
    (7.979, 2.37, 1.72151),  # 10
    (-54.383, 2.05, None),
    (0.0, 2.55, None),
    (0.0, 10.1, 1.60311),
    (0.0, 1.11, None),
    (13.766, 5.32, 1.497),  # 15
    (-9.495, 0.8, 1.804),
    (-15.473, 0.89, None),
    (16.235, 0.8, 2.001),
    (7.488, 4.05, 1.497),
    (750.003, 18.34, None),  # 20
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=65.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
