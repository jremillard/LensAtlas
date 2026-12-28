"""US10754127B2/table-1: microscope objective, 13 elements, 57 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 34.229

ROWS = [  # radius (0 is flat), thickness, index
    (174.5, 13.25, 1.671024),  # 1
    (-3200.0, 1.0, None),
    (69.98, 15.6, 1.739999),
    (150.714, 31.92, None),
    (222.59, 4.0, 1.746931),  # 5
    (26.42, 30.5, None),
    (-336.84, 25.0, 1.612934),
    (38.68, 8.12, None),
    (50.35, 19.8, 1.671024),
    (-44.253, 0.5, None),  # 10
    (0.0, 0.5, None),
    (89.77, 7.3, 1.656913),
    (-30.2, 2.5, 1.805181),
    (32.214, 1.57, None),
    (36.85, 10.4, 1.656913),  # 15
    (-24.21, 25.0, 1.805181),
    (89.0, 1.0, None),
    (122.0, 29.9, 1.846663),
    (-55.534, 0.3, None),
    (52.986, 3.1, 1.746931),  # 20
    (26.89, 10.5, 1.846663),
    (114.485, 0.5, None),
    (21.8, 6.3, 1.846663),
    (17.039, 19.462, None),
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["f"] = float(lens.fl_obj)
print(json.dumps(out))
