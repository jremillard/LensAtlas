"""Endoscope objective with an image inside, 10 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.0995592  # from F/10, not given

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.393, 1.88299),  # 1
    (0.0, 0.079, None),
    (0.0, 0.416, 2.001),
    (-0.473, 0.628, 1.89286),
    (-1.106, 0.328, None),  # 5
    (1.541, 0.559, 2.001),
    (3.395, 2.785, None),
    (1.491, 0.726, 1.883),
    (-4.662, 0.079, None),
    (-2.877, 0.236, 1.89286),  # 10
    (5.544, 0.57, None),
    (0.937, 0.616, 1.89286),
    (3.675, 0.079, None),
    (0.0, 0.063, None),
    (-0.675, 0.236, 1.95906),  # 15
    (1.705, 0.079, None),
    (-1.295, 0.478, 1.83481),
    (-0.783, 0.079, None),
    (1.588, 0.631, 1.72916),
    (-2.008, 0.236, 1.84666),  # 20
    (5.952, 0.348, None),
    (0.0, 2.474, 1.5592),
    (0.0, 0.236, 1.51633),  # 23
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
lens = build(ROWS, angle=62.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
