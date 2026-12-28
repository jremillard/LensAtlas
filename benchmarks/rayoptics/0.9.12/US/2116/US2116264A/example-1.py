"""US2116264A/example-1: wide-angle lens, 5 elements, 194.5 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 194.5 / 5.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.15, 14.33, (1.6202, 60.4)),  # 1
    (54.15, 0.06, None),
    (29.45, 1.61, (1.7174, 29.5)),
    (23.75, 21.06, None),
    (0.0, 19.5, None),  # 5: stop
    (-23.75, 1.61, (1.7174, 29.5)),
    (-29.45, 0.06, None),
    (-55.65, 6.2, (1.6202, 60.4)),
    (-44.05, 0.06, None),
    (-47.9, 10.7, (1.6202, 60.4)),  # 10
    (-38.95, 152.9768, None),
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
