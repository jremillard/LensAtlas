"""US4170403A/example-1: camera lens, 5 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.4169, 0.0423, (1.5163, 64.1)),  # 1
    (0.4143, 0.254, None),
    (0.7614, 0.3386, (1.757, 47.9)),
    (-1.339, 0.04976, None),
    (0.0, 0.09694, None),  # 5: stop
    (-0.58, 0.0705, (1.7407, 27.8)),
    (1.4698, 0.0372, None),
    (-0.8472, 0.0592, (1.6968, 55.5)),
    (-0.5243, 0.0028, None),
    (-13.986, 0.0874, (1.713, 53.9)),  # 10
    (-0.6324, 1.1161, None),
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
