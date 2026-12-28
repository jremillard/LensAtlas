"""US5739957A/embodiment-4: microscope objective, 10 elements, 9 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (-22.04, 1.7, 1.50378),  # 1
    (11.796, 5.0, 1.59551),
    (-67.229, 3.27, None),
    (27.168, 1.7, 1.59551),
    (13.357, 7.0, 1.43389),  # 5
    (-10.509, 1.6, 1.6134),
    (-62.596, 1.65, None),
    (15.8, 3.49, 1.497),
    (73.493, 4.05, None),
    (10.035, 4.5, 1.497),  # 10
    (-20.224, 1.5, 1.59551),
    (15.403, 3.49, None),
    (6.033, 2.0, 1.497),
    (27.007, 0.19, None),
    (3.451, 2.9, 1.617),  # 15
    (2.609, 0.85, None),
    (0.0, 0.17, 1.523),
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
print(json.dumps(out))
