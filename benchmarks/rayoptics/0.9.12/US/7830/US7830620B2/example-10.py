"""US7830620B2/example-10: six-element camera lens. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 23.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-27.54, 0.7, (1.7725, 49.6)),
    (5.94, 1.84, None),
    (13.84, 2.5, (1.788, 47.4)),
    (-19.55, 0.1, None),
    (9.44, 3.0, (1.8348, 42.7)),
    (-16.44, 1.27, None),
    (0.0, 0.77, None),  # stop
    (-7.45, 1.07, (1.9229, 18.9)),
    (8.72, 0.57, None),
    (0.0, 2.5, (1.883, 40.8)),
    (-7.0, 0.1, None),
    (9.3, 2.2, (1.5831, 59.4)),
    (-57.01, 3.95, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 1.2, None),
]


def build(rows, stop, angle):
    """`stop` is the position in `rows`, from 1."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=6.77 / 2)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == stop:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, 7, HALF_FIELD)
out = {"f": first_order(lens).efl}
for element, front in enumerate((1, 3, 5, 8, 10, 12), start=1):
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    alone = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{element}"] = first_order(build(alone, 1, 1.0)).efl
# Without the plate, the paraxial focus is the back focus in air.
out["bf"] = first_order(build(ROWS[:13], 7, 1.0)).bfl
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
