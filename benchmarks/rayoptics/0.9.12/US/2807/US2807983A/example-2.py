"""US2807983A/example-2: camera lens, 6 elements, 100 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (59.606, 9.087, (1.717, 47.9)),  # 1
    (161.485, 0.104, None),
    (34.105, 9.021, (1.691, 54.8)),
    (102.703, 3.786, None),
    (126.178, 4.297, (1.7274, 28.4)),  # 5
    (21.393, 13.47, None),
    (0.0, 10.005, None),  # 7: stop
    (-22.424, 2.272, (1.6034, 38)),
    (-28.35, 0.104, None),
    (-1612.96, 11.737, (1.713, 53.9)),  # 10
    (-36.188, 5.339, None),
    (-44.612, 1.761, (1.6034, 42.5)),
    (-60.297, 50.725, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
