"""Wide-angle lens, 4 elements, 1 mm, f/5.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.199203

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.208, 1.7682),  # 1
    (0.7696, 0.3432, None),
    (0.0, 0.1352, None),
    (0.0, 0.416, 1.52287),
    (0.0, 0.0416, None),  # 5
    (1.765, 0.7072, 1.84666),
    (0.0, 0.104, None),
    (0.0, 0.0312, None),
    (0.0, 0.5512, 1.72916),
    (-1.324, 0.0208, None),  # 10
    (0.0, 0.0312, None),
    (0.0, 1.0401, 1.494),
    (0.0, 0.624, None),
    (0.0, 0.0312, None),
    (6.3007, 0.7072, 1.883),  # 15
    (0.0, 0.0104, 1.56384),
    (0.0, 0.416, 1.511),
    (0.0, 0.0088, 1.56384),
    (0.0, 0.0, None),
    (0.0, 0.0674, None),  # 20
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
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)]))
lens = build(ROWS, angle=58.35)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
