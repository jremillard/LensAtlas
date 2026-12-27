"""US11092790B2/example-1: camera lens, 8 elements, 24.267 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 24.267 / 1.85
HALF_FIELD = 21.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (191.20967, 0.99, (1.713, 53.87)),  # 1
    (21.78713, 2.68, None),
    (0.0, 3.57, (1.84667, 23.79)),
    (-47.87325, 6.2, None),
    (16.78523, 5.1, (1.80401, 46.57)),  # 5
    (-30.357, 1.75, (1.61293, 37.01)),
    (15.55703, 5.08, None),
    (0.0, 6.2, None),  # 8: stop
    (-10.42256, 2.57, (1.84667, 23.79)),
    (65.348, 4.28, (1.58913, 61.25)),  # 10
    (-14.60676, 0.19, None),
    (0.0, 7.2, (1.85151, 40.73)),
    (-32.27998, 0.23, None),
    (53.50733, 8.0, (1.85151, 40.73)),
    (-100.00663, 10.0, None),  # 15
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 12.151, None),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
