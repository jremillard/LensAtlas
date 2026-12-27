"""US7280283B1/example-2: seven-element 1 mm endoscope objective, finite object. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 34.508
OBJECT_DISTANCE = 14.9395

HIGH = (1.883, 40.76)

ROWS = [  # radius (0 is flat), thickness, glass
    (0.0, 0.2988, (1.7682, 71.79)),
    (0.0, 0.2134, None),
    (4.542, 0.1921, HIGH),
    (0.8204, 0.1921, None),
    (0.0, 2.561, HIGH),
    (0.0, 0.0128, None),  # 6, stop
    (0.0, 0.4695, (1.72916, 54.68)),
    (-1.7253, 0.2988, None),
    (1.6404, 0.5976, HIGH),
    (0.0, 0.2134, None),
    (-1.5832, 0.6701, (1.7552, 27.51)),
    (1.5832, 0.1067, None),
    (0.0, 0.5976, HIGH),
    (-1.6404, 0.0427, None),
    (2.4889, 0.2134, (1.84666, 23.78)),
    (1.0321, 0.636, (1.48749, 70.23)),
    (-2.8462, 0.222, None),
    (0.0, 0.6829, (1.514, 75.0)),
    (0.0, 0.0085, (1.51, 63.0)),
    (0.0, 0.2134, (1.51633, 64.14)),
    (0.0, 0.0128, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=1.0 / 7.92)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT_DISTANCE
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 6:
        sm.set_stop()
opm.update_model()

fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
fod = opm["analysis_results"]["parax_data"].fod
print(json.dumps({"f": fod.efl, "ih": abs(float(ray[-1][0][1]))}))
