"""US2382669A/example-1: camera lens, 6 elements, 100 mm, f/3.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 3.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (34.4, 4.7, (1.516, 64)),  # 1
    (-200, 2.0, (1.617, 36.6)),
    (82.2, 7.7, None),
    (23.5, 3.7, (1.516, 64)),
    (266.7, 1.6, (1.617, 36.6)),  # 5
    (43.8, 5.1, None),
    (0.0, 23.0, None),  # 7: stop
    (-13.6, 2.0, (1.611, 57.2)),
    (-72.6, 4.0, (1.605, 38.2)),
    (-22.3, 32.7, None),  # 10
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
