"""Endoscope objective, 6 elements, 0.5262 mm, f/2.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 0.177172

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.2227, 1.88815),  # 1
    (0.6837, 0.5233, None),
    (-3.1793, 0.4788, 1.97189),
    (-1.8898, 0.2673, None),
    (0.0, 0.4454, 1.49557),  # 5
    (0.0, 0.0, None),
    (0.0, 0.2116, None),
    (-7.9376, 0.5902, 1.88815),
    (-1.4053, 0.0891, None),
    (2.1058, 0.7016, 1.69979),  # 10
    (-1.3563, 0.3007, 1.97189),
    (0.0, 0.2906, None),
    (1.6281, 0.8352, 1.51825),
    (0.0, 0.01, 1.515),
    (0.0, 0.3898, 1.507),  # 15
    (0.0, 0.0, None),  # 16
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
lens = build(ROWS, angle=66.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
