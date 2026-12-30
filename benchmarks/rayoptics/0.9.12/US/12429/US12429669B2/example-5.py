"""Wide-angle lens, 10 elements, 3.97 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.13429

ROWS = [  # radius (0 is flat), thickness, index
    (28.676, 1.5, 2.001),  # 1
    (7.352, 5.23, None),
    (750.013, 0.98, 2.00069),
    (15.922, 1.7, None),
    (0.0, 9.9, 1.60311),  # 5
    (0.0, 2.61, None),
    (-37.532, 1.54, 1.51823),
    (-11.282, 2.0, None),
    (-16.12, 0.5, 1.91082),
    (6.48, 2.28, 1.80809),  # 10
    (-20.068, 2.05, None),
    (0.0, 4.01, None),
    (0.0, 8.32, 1.60311),
    (0.0, 1.0, None),
    (12.083, 4.04, 1.51633),  # 15
    (-20.607, 1.16, None),
    (36.247, 4.18, 1.497),
    (-8.255, 0.8, 2.001),
    (-22.198, 0.5, None),
    (16.406, 0.8, 1.95375),  # 20
    (7.2, 4.1, 1.497),
    (750.105, 15.62, None),  # 22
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
lens = build(ROWS, angle=72.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
