"""US11092788B2/example-3: camera lens, 10 elements, 16.43 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 16.43 / 1.84
HALF_FIELD = 30.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (38.1623, 1.81, (1.85151, 40.73)),  # 1
    (15.45359, 4.3, None),
    (0.0, 1.0, (1.48749, 70.42)),
    (19.96225, 3.31, None),
    (0.0, 5.77, (1.90366, 31.42)),  # 5
    (-41.01353, 3.3, None),
    (29.60975, 9.58, (1.713, 53.87)),
    (-29.60975, 0.24, None),
    (0.0, 1.0, (1.62589, 35.71)),
    (33.39281, 7.69, None),  # 10
    (0.0, 5.2, None),  # 11: stop
    (-12.32758, 1.0, (1.69895, 30.05)),
    (0.0, 0.56, None),
    (-43.45462, 4.57, (1.80401, 46.57)),
    (-17.7358, 0.58, None),  # 15
    (164.25602, 1.24, (1.84667, 23.79)),
    (29.279, 4.5, (1.618, 63.4)),
    (-29.279, 1.04, None),
    (46.98786, 4.46, (1.80401, 46.57)),
    (-75.82447, 10.0, None),  # 20
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 11.205, None),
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
