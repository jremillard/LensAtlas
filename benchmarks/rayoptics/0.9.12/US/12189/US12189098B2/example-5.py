"""US12189098B2/example-5: nine-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, half field, d4, d6, d8, d15, d17
    1: (68.17, 8.9, 1.38, 7.04, 43.09, 20.26, 7.23),
    2: (126.83, 4.79, 36.37, 13.55, 1.59, 8.08, 19.41),
    3: (156.8, 3.89, 48.03, 2.32, 1.15, 2.42, 25.06),
}


def rows(d4, d6, d8, d15, d17):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 21."""
    return [
        (46.858, 7.63, (1.497, 81.5)),
        (-79.53, 2.83, None),
        (-71.562, 1.3, (1.883, 40.8)),
        (-274.316, d4, None),
        (-77.084, 0.8, (1.57099, 50.8)),
        (53.024, d6, None),
        (107.81, 0.81, (1.95906, 17.5)),
        (193.512, d8, None),
        (24.269, 3.53, (1.48749, 70.2)),
        (-141.966, 8.43, None),
        (0.0, 8.12, None),  # stop
        (39.009, 1.71, (1.53775, 74.7)),
        (-57.992, 0.46, None),
        (-26.465, 0.6, (1.963, 24.1)),
        (-98.143, d15, None),
        (-34.48, 0.59, (1.497, 81.5)),
        (21.934, d17, None),
        (-706.48, 2.28, (1.92286, 18.9)),
        (-40.776, 6.78, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 11:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / 4.12, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # Without the plate, the paraxial focus is the back focus in air.
    out[f"bf_{position}"] = first_order(build(rows(*spaces)[:19], focal / 4.12, angle)).bfl
    if position == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
