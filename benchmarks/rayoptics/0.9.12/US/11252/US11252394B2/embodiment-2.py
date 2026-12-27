"""US11252394B2/embodiment-2: ten-element wide-angle lens. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 79.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.253, 1.75, (1.95375, 32.3)),
    (8.333, 7.72, None),
    (16.867, 0.95, (1.841, 43.2)),
    (6.574, 2.66, None),
    (-63.543, 1.0, (1.8475, 43)),
    (16.412, 0.07, None),
    (9.874, 1.56, (1.92286, 18.9)),
    (14.686, 5.29, None),
    (0.0, 8.0, (1.883, 40.8)),
    (-33.333, 8.26, None),
    (0.0, 2.0, None),  # stop
    (20.0, 8.0, (1.51633, 64.1)),
    (0.0, 7.9, None),
    (21.772, 2.26, (1.43875, 94.9)),
    (-32.397, 1.0, None),
    (-27.028, 2.62, (1.456, 90.9)),
    (-9.753, 0.66, None),
    (-8.981, 1.2, (1.963, 24.1)),
    (-18.86, 0.5, None),
    (17.051, 3.5, (1.43875, 94.7)),
    (-24.348, 14.73, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=3.25 / 2.8)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 11:
        sm.set_stop()
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
print(json.dumps({"f": fod.efl, "bf": fod.bfl, "ih": abs(float(ray[-1][0][1]))}))
