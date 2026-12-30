"""Endoscope objective with an image inside, 13 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.0999899  # from F/10, not given

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4, 1.88299),  # 1
    (0.0, 0.1, None),
    (0.0, 0.535, 1.72916),
    (-0.489, 0.314, 1.89286),
    (-1.137, 0.081, None),  # 5
    (-4.707, 0.531, 1.7725),
    (-1.382, 0.081, None),
    (9.424, 0.519, 1.8919),
    (-2.946, 0.892, None),
    (1.308, 0.661, 2.001),  # 10
    (14.334, 0.121, None),
    (-13.335, 0.243, 1.89286),
    (0.733, 1.522, None),
    (3.746, 0.243, 1.7847),
    (0.836, 0.734, 1.738),  # 15
    (-2.071, 0.081, None),
    (0.738, 1.05, 1.48749),
    (-3.192, 0.118, None),
    (-0.537, 0.243, 1.84666),
    (1.222, 0.091, None),  # 20
    (-1.755, 0.793, 1.62041),
    (-1.134, 0.081, None),
    (3.343, 0.714, 1.59522),
    (-1.692, 0.243, 1.89286),
    (-2.31, 0.336, None),  # 25
    (0.0, 2.799, 1.5592),  # 26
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
lens = build(ROWS, angle=78.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
