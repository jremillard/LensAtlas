"""US10587786B2/example-3: two-element camera lens. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # stop
    (3.3194, 1.7, (1.65844, 50.84)),
    (-2.1131, 0.5, (1.7552, 27.57)),
    (-14.8694, 3.65, None),
    (0.0, 0.10277, None),
]


def build(rows):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=5 / 10)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 1:
            sm.set_stop()
    sm.ifcs[-1].profile.r = -10.0  # curved image
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


# The last surface with power is surface 4.
print(json.dumps({"f": build(ROWS).efl, "bf": build(ROWS[:4]).bfl}))
