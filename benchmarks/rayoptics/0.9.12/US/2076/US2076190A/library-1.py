"""US2076190A/library-1: Petzval projection lens with field flattener, f/1.6. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D = 587.5618  # nm
FIELDS = (0.0, 5.0, 8.0)

FRONT = (1.52628, 59.6)
MIDDLE = (1.51685, 64.0)
FLINT = (1.61644, 36.6)

ROWS = [  # radius, thickness, (index, Abbe number)
    (71.4, 21.9, FRONT),  # stop
    (-68.3, 3.52, FLINT),
    (936.0, 77.3, ()),
    (34.75, 17.54, MIDDLE),
    (-53.4, 3.52, FLINT),
    (235.5, 19.6, ()),
    (-34.75, 1.985, FLINT),
    (-246.8, 5.33789, ()),
]


def build(rows):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=0.1)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=8.0, flds=list(FIELDS))
    osp["wvls"] = WvlSpec([(D, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *glass])
        if number == 1:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = first_order(build(ROWS))

print(
    json.dumps(
        {
            "f": lens.efl,
            "f_1_3": first_order(build(ROWS[:3])).efl,
            "f_4_6": first_order(build(ROWS[3:6])).efl,
            "f_7_8": first_order(build(ROWS[6:])).efl,
            "bf": lens.bfl,
        }
    )
)
