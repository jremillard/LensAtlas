"""US3942876A/table-1: telephoto lens, 7 elements, 300 mm, f/4.5. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (86.177, 10, (1.498, 66.7)),
    (-4025.35, 0.3, None),
    (68.91, 13.3, (1.533, 45.9)),
    (-177.8, 0, None),
    (-177.8, 6, (1.613, 43.8)),
    (0.0, 1.81, None),
    (3140.932, 6, (1.847, 23.8)),
    (83.236, 29.136, None),
    (0.0, 29.136, None),  # stop
    (-322.731, 5.794, (1.785, 25.6)),
    (-52.222, 3.796, None),
    (-40.0201, 6.28, (1.816, 44.5)),
    (-419.537, None, None),  # 13: changes when focusing
    (132.6794, 3.828, (1.516, 64.0)),
    (76.992, 93.39, None),
]


def build(rows, stop, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == stop:
            sm.set_stop()
    opm.update_model()
    return opm


def focused(focus_space):
    rows = list(ROWS)
    rows[12] = (rows[12][0], focus_space, None)
    return rows


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(focused(1.22), STOP, 300 / 4.5)
out = {"f": first_order(lens).efl, "bf": first_order(lens).bfl}
corrector = build([ROWS[-2], (ROWS[-1][0], 0.0, None)], 1, 1.0)
out["f_corrector"] = first_order(corrector).efl
print(json.dumps(out))
