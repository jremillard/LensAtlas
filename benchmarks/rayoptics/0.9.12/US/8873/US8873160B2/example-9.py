"""US8873160B2/example-9: thirteen-element spherical lens. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 7.655

ROWS = [  # radius (0 is flat), thickness, glass
    (736.85, 4.5, (1.64231, 33.31)),
    (-49.055, 0.1, None),
    (57.047, 3.59, (1.62409, 40.42)),
    (-413.948, 1.3, None),
    (-52.542, 1.6, (1.85354, 25.99)),
    (730.454, 0.1, None),
    (24.765, 4.06, (1.49199, 69.72)),
    (112.273, 6.03, None),
    (115.684, 1.2, (1.71077, 55.33)),
    (14.935, 3.02, None),
    (-83.024, 1.2, (1.63934, 41.67)),
    (14.728, 3.07, (1.8642, 40.46)),
    (-114.864, 7.62, None),
    (0.0, 5.05, None),
    (66.55, 2.96, (1.55027, 63.99)),
    (-56.974, 0.1, None),
    (34.901, 4.0, (1.70049, 55.71)),
    (-19.476, 1.2, (1.84666, 23.78)),
    (-63.227, 0.93, None),
    (60.865, 1.2, (1.883, 40.77)),
    (12.486, 24.89, None),
    (-25.0, 1.2, (1.48904, 70.07)),
    (40.0, 4.5, (1.85998, 28.2)),
    (-27.362, 13.13, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=84.2 / 3.5)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == 14:
        sm.set_stop()
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
fld = osp["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, D_NM)
print(json.dumps({"f": fod.efl, "bf": fod.bfl, "ih": abs(float(ray[-1][0][1]))}))
