"""Wide-angle lens, 10 elements, 2.95 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.7375

ROWS = [  # radius (0 is flat), thickness, index
    (37.852, 1.5, 1.6779),  # 1
    (10.15, 7.75, None),
    (94.571, 0.98, 1.95375),
    (13.924, 23.23, None),
    (0.0, 9.58, 2.00069),  # 5
    (0.0, 5.31, None),
    (-749.999, 1.4, 1.56732),
    (-29.597, 2.0, None),
    (19.516, 0.5, 1.8515),
    (4.83, 1.62, 1.7552),  # 10
    (11.726, 0.87, None),
    (-12.07, 1.38, 1.62004),
    (-9.839, 2.0, None),
    (0.0, 2.45, None),
    (0.0, 6.04, 2.00069),  # 15
    (0.0, 3.81, None),
    (13.248, 4.86, 1.497),
    (-8.191, 0.8, 1.90043),
    (-12.068, 3.16, None),
    (17.035, 0.8, 1.91082),  # 20
    (6.351, 3.7, 1.55032),
    (750.014, 15.86, None),  # 22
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
