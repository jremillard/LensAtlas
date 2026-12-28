"""US5774272A/embodiment-3: microscope objective, 7 elements, 100 mm, NA 0.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 20

ROWS = [  # radius (0 is flat), thickness, index
    (26.602, 5.0, 1.43385),  # 1
    (-41.591, 1.3, 1.713),
    (308.98, 0.1, None),
    (20.254, 3.5, 1.49782),
    (112.38, 5.5, None),  # 5
    (16.113, 4.5, 1.49782),
    (0.0, 5.5, 1.552),
    (8.158, 8.5, None),
    (-7.229, 2.5, 1.64006),
    (-71.787, 14.8, None),  # 10
    (47.216, 3.2, 1.72342),
    (-29.548, 8.88, None),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))
