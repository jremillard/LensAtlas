"""Telephoto lens, 22 elements, 780 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 97.5

ROWS = [  # radius (0 is flat), thickness, index
    (195.329, 8.988, 1.433837),  # 1
    (-26364.519, 0.5, None),
    (109.812, 9.691, 1.433837),
    (284.676, 60.82, None),
    (114.988, 2.7, 1.883),  # 5
    (58.226, 9.887, 1.437001),
    (257.69, 1.0, None),
    (82.822, 10.837, 1.437001),
    (-150.828, 2.5, 1.48749),
    (114.026, 9.268, None),  # 10
    (69.04, 1.8, 1.883),
    (52.239, 4.278, 1.66382),
    (68.88, 36.122, None),
    (0.0, 14.926, None),
    (-6404.001, 1.4, 1.48749),  # 15
    (60.905, 24.011, None),
    (-62.158, 3.0, 1.48749),
    (-50.943, 1.5, None),
    (-348.24, 3.5, 1.61266),
    (-40.905, 1.2, 1.59319),  # 20
    (107.146, 2.7, None),
    (-282.696, 1.2, 1.59349),
    (118.438, 2.0, None),
    (34.139, 6.3, 1.58144),
    (-31.938, 1.4, 1.59319),  # 25
    (86.99, 3.741, None),
    (-81.495, 1.4, 1.92286),
    (36.499, 6.0, 1.62004),
    (-51.643, 4.422, None),
    (70.463, 7.0, 1.66446),  # 30
    (-28.039, 1.4, 1.59319),
    (-52.198, 2.0, None),
    (-52.381, 1.4, 1.883),
    (27.748, 9.0, 1.737999),
    (-26.889, 1.4, 1.883),  # 35
    (-195.546, 92.184552, None),  # 36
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
lens = build(ROWS, angle=1.565)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
