"""Miniature camera lens, 5 elements, 3.833 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.384123  # from F/10, not given

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.038375, -0.010732, 0.083925, -0.33941, 0.73876, -0.99463, 0.74666, -0.26876),
    3: (-69.928, -0.014026, -0.26542, 1.1848, -2.9104, 4.1601, -3.2327, 1.0053),
    4: (95.069, -0.07417, 0.14183, 0.033331, -0.11135, 0.1253, -0.016824, -0.069004),
    5: (31.373, -0.10059, 1.0522, -5.8678, 20.972, -42.93, 46.708, -21.079),
    6: (93.005, -0.23582, 0.47237, -3.1396, 11.868, -25.469, 29.308, -14.118),
    7: (60.044, -0.17639, -0.012147, 0.31884, -0.78937, 1.0431, -0.63724, 0.1441),
    8: (6.6145, -0.082445, 0.084999, -0.13747, 0.13259, -0.060789, 0.013138, -0.0010878),
    9: (-1.12, 0.22464, -0.22611, 0.18546, -0.092558, 0.027349, -0.0044565, 0.00030592),
    10: (-15.443, -0.08489, 0.032502, -0.0050686, 0.00072156, -0.00014686, 1.9136e-05, -9.1676e-07),
    11: (-13.092, -0.08229, 0.036583, -0.014835, 0.0038036, -0.00060118, 5.3742e-05, -1.9841e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.315, 0.356, 1.5441),  # 1
    (0.0, 0.257, 1.5441),  # 2: stop
    (5.668, 0.076, None),
    (22.389, 0.238, 1.6614),
    (5.063, 0.397, None),  # 5
    (-8.248, 0.349, 1.6614),
    (-18.483, 0.434, None),
    (-7.701, 0.608, 1.5441),
    (-1.104, 0.282, None),
    (-2.648, 0.333, 1.5352),  # 10
    (1.635, 0.299, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.561, None),  # 13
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
lens = build(ROWS, angle=39.615)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
