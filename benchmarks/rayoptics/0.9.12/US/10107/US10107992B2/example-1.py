"""US10107992B2/example-1: telephoto lens, 17 elements, 293.94 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 293.94 / 4.08
HALF_FIELD = 2.115

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (82.391, 10.5, (1.48749, 70.23)),  # 1
    (280.921, 45.6, None),
    (82.52, 2.96, (1.741, 52.64)),
    (47.128, 9.79, (1.437, 95.1)),
    (346.425, 1.3, None),  # 5
    (74.653, 9.45, (1.437, 95.1)),
    (-119.184, 2.38, (1.8061, 40.92)),
    (164.514, 28.52, None),
    (77.016, 1.9, (1.7725, 49.6)),
    (41.957, 7.34, (1.54814, 45.79)),  # 10
    (-263.942, 3.95, None),
    (0.0, 20.3, None),  # 12: stop
    (164.735, 1.88, (1.8081, 22.76)),
    (-172.861, 0.97, (1.713, 53.87)),
    (26.686, 24.21, None),  # 15
    (30.684, 3.61, (1.497, 81.61)),
    (529.265, 3.3, None),
    (182.862, 3.25, (1.8081, 22.76)),
    (-38.287, 0.9, (1.60311, 60.64)),
    (20.648, 5.08, None),  # 20
    (-26.287, 0.9, (1.713, 53.87)),
    (124.505, 2.28, None),
    (60.842, 8.12, (1.58313, 59.38)),
    (-24.754, 1.8, (1.92286, 20.88)),
    (-40.288, 0.29, None),  # 25
    (112.212, 9.46, (1.72047, 34.71)),
    (-22.904, 1.8, (1.92286, 20.88)),
    (-44.272, 31.75, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 0.8, None),  # 30
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
