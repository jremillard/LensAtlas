"""US8547645B2/embodiment-1: camera lens, 8 elements, 58.6 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 58.6 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (51.415, 4.78, (1.7725, 49.6)),  # 1
    (622.841, 0.1, None),
    (26.687, 5.0, (1.734, 51.1)),
    (43.309, 3.339, None),
    (87.868, 2.0, (1.69895, 30.1)),  # 5
    (19.416, 8.3878, None),
    (0.0, 3.75, None),  # 7: stop
    (-21.047, 1.2, (1.72825, 28.3)),
    (39.981, 7.92, (1.8061, 33.3)),
    (-31.28, 0.1, None),  # 10
    (0.0, 3.0, (1.83481, 42.7)),
    (-62.328, 1.05, None),
    (0.0, 3.5, (1.8042, 46.5)),
    (-50.854, 1.663, None),
    (-44.358, 1.2, (1.72825, 28.3)),  # 15
    (-126.89, 33.2895, None),
    (0.0, 3.7, (1.5168, 64.2)),
    (0.0, 1.0, None),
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
