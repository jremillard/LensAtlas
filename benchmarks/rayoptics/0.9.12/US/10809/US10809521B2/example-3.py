"""Endoscope objective, 6 elements, 1.037 mm, f/2.993. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.346475

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.45, 1.888),  # 1
    (1.366, 1.05, None),
    (-5.321, 1.0, 1.972),
    (-3.677, 0.65, None),
    (0.0, 0.89, 1.496),  # 5
    (0.0, 0.07, None),
    (0.0, 0.31, None),
    (283.432, 1.18, 1.888),
    (-2.872, 0.18, None),
    (4.817, 1.62, 1.7),  # 10
    (-2.541, 0.8, 1.972),
    (-589.562, 0.51, None),
    (3.511, 1.24, 1.518),
    (0.0, 0.02, 1.515),
    (0.0, 0.78, 1.507),  # 15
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
lens = build(ROWS, angle=67.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
