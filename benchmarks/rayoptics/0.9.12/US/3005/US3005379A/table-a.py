"""US3005379A/table-a: camera lens, 7 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.99, 18.24, (1.6779, 55.5)),  # 1
    (-456.9, 3.01, (1.6889, 31.2)),
    (296.75, 0.32, None),
    (38.38, 10.94, (1.67, 47.2)),
    (60.52, 4.49, (1.6166, 36.6)),  # 5
    (25.33, 11.21, None),
    (0.0, 12.0, None),  # 7: stop
    (-34.69, 3.61, (1.6727, 32.2)),
    (126.21, 15.43, (1.6583, 57.3)),
    (-49.54, 0.32, None),  # 10
    (214.42, 9.5, (1.744, 44.9)),
    (-85.21, 57.99, None),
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
