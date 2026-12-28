"""US7158310B2/embodiment-2: microscope objective, 8 elements, 45 mm, NA 0.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (20.2479, 4.6804, 1.43875),  # 1
    (-18.2063, 1.8817, 1.48749),
    (69.4925, 0.2325, None),
    (12.9154, 4.8401, 1.497),
    (0.0, 0.3451, None),  # 5
    (7.3261, 3.3001, 1.43875),
    (48.905, 1.7801, 1.741),
    (4.6759, 5.0902, None),
    (-7.7218, 1.4762, 1.741),
    (10.6413, 8.0333, 1.497),  # 10
    (-13.2301, 1.0057, None),
    (16.3327, 2.5851, 1.51633),
    (-22.0338, 13.128, None),
    (0.0, 0.17, 1.521),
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
