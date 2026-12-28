"""US2252682A/example-2: camera lens, 7 elements, 100 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 100 / 1.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.7, 12.9, (1.617, 55)),  # 1
    (505, 0.1, None),
    (37.5, 15.7, (1.541, 59.9)),
    (0.0, 3.9, (1.649, 33.8)),
    (26.3, 10.0, None),  # 5
    (0.0, 6.0, None),  # 6: stop
    (-43.5, 3.5, (1.516, 64)),
    (196, 3.9, (1.72, 29.3)),
    (44.8, 13.3, (1.744, 45.8)),
    (-65.4, 6.3, None),  # 10
    (89, 5.3, (1.617, 55)),
    (0.0, 49.2691, None),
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
