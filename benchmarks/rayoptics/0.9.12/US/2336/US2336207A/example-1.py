"""US2336207A/example-1: camera lens, 8 elements, 100 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 100 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (95.2, 12.3, (1.755, 47.2)),  # 1
    (903, 0.4, None),
    (45.2, 19.2, (1.617, 55)),
    (-185.8, 4.0, (1.649, 33.8)),
    (30.8, 13.9, None),  # 5
    (-53.5, 4.0, (1.558, 45.5)),
    (40.9, 9.9, (1.511, 63.5)),
    (-3980, 6.0, (1.755, 47.2)),
    (-82.7, 2.6, None),
    (0.0, 3.0, None),  # 10: stop
    (321, 4.0, (1.617, 38.5)),
    (55.8, 12.3, (1.755, 47.2)),
    (-127.9, 48.7, None),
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
