"""US3942876A/table-3: telephoto lens, 6 elements, 135 mm, f/2.3. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.237, 12.918, (1.623, 56.9)),
    (759.41, 3.977, None),
    (40.464, 8.653, (1.498, 65.1)),
    (103.15, 3.806, None),
    (-317.56, 4, (1.805, 25.5)),
    (36.719, 11.7335, None),
    (0.0, 11.7335, None),  # stop
    (101.995, 6.936, (1.699, 30.1)),
    (-64.646, 15.544, None),
    (-41.418, 2.8, (1.806, 40.7)),
    (-645.29, None, None),  # 11: changes when focusing
    (-187.767, 3.4, (1.596, 39.2)),
    (-96.478, 40.485, None),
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


lens = build(focused(1), STOP, 135 / 2.3)
out = {"f": first_order(lens).efl, "bf": first_order(lens).bfl}
corrector = build([ROWS[-2], (ROWS[-1][0], 0.0, None)], 1, 1.0)
out["f_corrector"] = first_order(corrector).efl
print(json.dumps(out))
