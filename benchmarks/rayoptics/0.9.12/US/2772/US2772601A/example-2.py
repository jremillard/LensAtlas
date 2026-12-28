"""US2772601A/example-2: camera lens, 6 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (73.79, 9.0, (1.717, 48)),  # 1
    (583.3, 2.5, (1.50137, 56.6)),
    (28.97, 18.36, None),
    (49.5, 10.0, (1.72019, 50.2)),
    (0.0, 21.4, (1.5927, 35.4)),  # 5
    (41.2, 7.0, None),
    (0.0, 1.0, None),  # 7: stop
    (-490, 2.5, (1.57501, 41.3)),
    (37, 12.1, (1.6425, 58.1)),
    (-45.55, 96.6645, None),  # 10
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
print(json.dumps(out))
