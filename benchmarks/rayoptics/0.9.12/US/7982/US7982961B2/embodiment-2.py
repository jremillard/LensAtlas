"""US7982961B2/embodiment-2: microscope objective, 12 elements, 8.99 mm, NA 0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 17.081

ROWS = [  # radius (0 is flat), thickness, index
    (11.7872, 3.6028, 1.738),  # 1
    (30.8886, 1.0053, 1.618),
    (9.0745, 5.0, None),
    (-17.2984, 1.6702, 1.51633),
    (72.449, 2.0, None),  # 5
    (-121.7083, 4.5611, 1.43875),
    (-10.5534, 2.0, 1.63775),
    (-24.4445, 1.0, None),
    (48.7196, 11.2828, 1.43875),
    (-10.8195, 1.0715, 1.63775),  # 10
    (-27.7141, 0.1266, None),
    (24.9665, 8.2035, 1.43875),
    (-25.2233, 2.0, 1.63775),
    (19.6992, 10.4025, 1.497),
    (-23.756, 0.1, None),  # 15
    (19.5161, 4.1424, 1.56907),
    (104.8848, 0.1, None),
    (8.5877, 11.3905, 1.6779),
    (5.4333, 1.001, None),
    (0.0, 0.17, 1.521),  # 20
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
