"""Endoscope objective with an image inside, 13 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.100056  # from F/10, not given

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.25, 2.001),  # 1
    (0.0, 0.05, None),
    (0.0, 0.552, 1.5168),
    (-0.515, 0.085, None),
    (-126.275, 0.4, 1.89286),  # 5
    (1.132, 1.053, 1.84666),
    (-1.511, 0.362, None),
    (2.252, 1.299, 1.8919),
    (-10.277, 0.085, None),
    (1.011, 0.551, 2.001),  # 10
    (1.499, 0.118, None),
    (-9.557, 0.255, 1.89286),
    (0.511, 0.365, None),
    (-0.972, 0.682, 1.85896),
    (0.723, 0.536, 1.8515),  # 15
    (-1.317, 0.085, None),
    (1.19, 0.415, 1.89286),
    (-5.203, 0.26, None),
    (0.0, 0.15, None),
    (-1.014, 0.789, 1.89286),  # 20
    (1.478, 0.096, None),
    (-2.33, 0.485, 1.83481),
    (-1.402, 0.085, None),
    (3.931, 0.601, 1.59522),
    (-0.999, 0.255, 1.78472),  # 25
    (-2.235, 1.622, None),
    (0.0, 2.971, 1.51633),  # 27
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(ROWS, angle=84.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
