"""US3804494A/example-1: telephoto lens, 6 elements, 100 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 100 / 5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.37, 3.0, (1.4875, 70.2)),  # 1
    (87.09, 1.5, None),
    (24.47, 1.5, (1.7283, 28.5)),
    (15.93, 3.0, (1.5014, 56.4)),
    (76.67, 10.0, None),  # 5
    (0.0, 1.5, (1.744, 44.8)),
    (59.87, 9.315, None),
    (0.0, 15.685, None),  # 8: stop
    (-12.05, 1.0, (1.713, 54)),
    (-83.24, 0.5, None),  # 10
    (355.59, 2.5, (1.5927, 35.5)),
    (-18.27, 25.5, None),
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
