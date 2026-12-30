"""Telephoto lens, 22 elements, 779.95 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 134.474

ROWS = [  # radius (0 is flat), thickness, index
    (267.172, 12.157, 1.433837),  # 1
    (-3942.417, 0.536, None),
    (129.878, 14.435, 1.433837),
    (334.092, 69.154, None),
    (130.441, 3.0, 1.883),  # 5
    (71.048, 15.415, 1.437001),
    (408.661, 1.0, None),
    (90.71, 16.409, 1.437001),
    (-185.763, 2.8, 1.48749),
    (138.066, 19.365, None),  # 10
    (88.996, 5.626, 1.66382),
    (214.056, 2.1, 1.883),
    (78.689, 29.715, None),
    (0.0, 14.482, None),
    (16674.224, 1.4, 1.48749),  # 15
    (64.208, 29.48, None),
    (-116.01, 3.0, 1.552981),
    (-69.086, 1.5, None),
    (-644.448, 4.5, 1.61266),
    (-48.05, 1.2, 1.59319),  # 20
    (72.757, 2.7, None),
    (-880.699, 1.2, 1.59349),
    (104.682, 2.0, None),
    (40.326, 7.576, 1.58144),
    (-39.781, 1.6, 1.59319),  # 25
    (960.48, 2.513, None),
    (-280.01, 1.6, 1.92286),
    (34.99, 5.733, 1.62004),
    (-146.116, 9.399, None),
    (73.204, 7.919, 1.62004),  # 30
    (-32.773, 1.6, 1.59319),
    (-531.178, 2.818, None),
    (-112.016, 1.6, 1.883),
    (37.168, 9.936, 1.737999),
    (-32.206, 1.6, 1.883),  # 35
    (-153.819, 76.370187, None),  # 36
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
lens = build(ROWS, angle=1.57)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
