"""US2158202A/example-1: camera lens, 6 elements, 100 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 100 / 1.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (93.2, 28.5, (1.5224, 59.6)),  # 1
    (-75.1, 4.75, (1.6164, 36.6)),
    (-2097, 38.3, None),
    (0.0, 38.0, None),  # 4: stop
    (67.3, 14.6, (1.5163, 64)),  # 5
    (-60.5, 3.64, (1.575, 42.7)),
    (411, 3.25, None),
    (85, 14.6, (1.5163, 64)),
    (-48.9, 3.64, (1.575, 42.7)),
    (-800, 27.65, None),  # 10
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
