"""US3942876A/table-2: telephoto lens, 6 elements, 135 mm, f/2.3. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.6583, 12.15, (1.6228, 56.9)),
    (-3538.8, 0.34, None),
    (45.5236, 11.13, (1.5168, 64.2)),
    (77.8311, 4.64, None),
    (-145.2645, 3.51, (1.80518, 25.5)),
    (35.1509, 9.61, None),
    (0.0, 9.61, None),  # stop
    (95.1885, 6.93, (1.64769, 33.8)),
    (-44.2681, 4.58, None),
    (-37.3576, 2, (1.6223, 53.1)),
    (-95.1509, None, None),  # 11: changes when focusing
    (62.1185, 2, (1.54814, 45.8)),
    (44.4264, 59.67, None),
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
    rows[10] = (rows[10][0], focus_space, None)
    return rows


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(focused(0.87), STOP, 135 / 2.3)
out = {"f": first_order(lens).efl, "bf": first_order(lens).bfl}
corrector = build([ROWS[-2], (ROWS[-1][0], 0.0, None)], 1, 1.0)
out["f_corrector"] = first_order(corrector).efl
print(json.dumps(out))
