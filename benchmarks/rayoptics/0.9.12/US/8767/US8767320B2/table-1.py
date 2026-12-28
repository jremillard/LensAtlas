"""US8767320B2/table-1: five-element wide-angle endoscope lens, near object. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr.wideangle import find_real_enp

D_NM = 587.5618
OBJECT_DISTANCE = 13.2
HALF_FIELD = 72.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.619, (1.883, 40.8)),
    (0.682, 0.199, None),
    (1.61, 0.724, (1.84666, 23.8)),
    (0.0, 0.0, None),
    (0.0, 0.086, None),  # stop
    (-3.174, 0.769, (1.883, 40.8)),
    (-1.13, 0.246, None),
    (14.325, 0.286, (1.92286, 18.9)),
    (1.585, 1.838, (1.7725, 49.6)),
    (-2.53, 1.002, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 0.0, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.179 / 5.7)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 5:
        sm.set_stop()
opm.update_model()

# find_real_enp traces the chief ray that leaves the object at the half field angle. trace_base
# would start at a point of the near object that belongs to the paraxial entrance pupil: another
# angle.
fld = osp["fov"].fields[1]
_, result = find_real_enp(opm, sm.stop_surface, fld, D_NM)
ray = result.pkg.ray
out = {"f": opm["analysis_results"]["parax_data"].fod.efl, "ih": abs(float(ray[-1][0][1]))}
print(json.dumps(out))
