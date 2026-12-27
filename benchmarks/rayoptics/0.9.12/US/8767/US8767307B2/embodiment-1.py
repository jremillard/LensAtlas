"""US8767307B2/embodiment-1: five-element endoscope objective. RayOptics 0.9.12."""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

E_NM = 546.074
HALF_FIELD = 66.5
EPD = 1.0 / 7.1

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.0588, None),
    (-0.8303, 0.4203, 1.73234),
    (-0.3175, 0.1051, 1.93429),
    (-0.5661, 0.021, None),
    (-2.9598, 0.5293, 1.53336),
    (-1.492, 0.021, None),
    (-11.9054, 0.4069, 1.73234),
    (-2.0416, 0.021, None),
    (1.6084, 0.3502, 1.53336),
    (1.146, 0.4678, None),
    (0.0, 0.4202, 1.51825),
    (0.0, 0.07, None),
    (0.0, -0.098499, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(E_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, index) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, index] if index else [radius, thickness])
    if i == 1:
        sm.set_stop()
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, E_NM)
try:
    ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, E_NM)
    height = abs(float(ray[-1][0][1]))
except TraceError:  # the chief ray is lost
    height = math.nan
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": height}
print(json.dumps(out))
