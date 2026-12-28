"""US2720814A/example-1: camera lens, 3 elements, 0.394 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.394 / 2.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.242, 0.074, (1.617, 55)),  # 1
    (-0.67, 0.0415, None),
    (-0.21, 0.025, (1.649, 33.8)),
    (0.1495, 0.0132, None),
    (0.325, 0.144, (1.651, 55.8)),  # 5
    (-0.1682, 0.3176, None),  # 6: stop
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
