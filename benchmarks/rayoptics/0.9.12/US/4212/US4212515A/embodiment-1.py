"""US4212515A/embodiment-1: microscope objective, 7 elements, 1 mm, NA 0.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.92

ROWS = [  # radius (0 is flat), thickness, index
    (-1.0903, 0.3111, 1.6134),  # 1
    (86.2812, 0.5401, 1.6779),
    (-2.5059, 0.0628, None),
    (3.0944, 0.3014, 1.497),
    (-4.9513, 3.1525, None),  # 5
    (4.9268, 0.3145, 1.497),
    (-1.1203, 0.1155, 1.7618),
    (-3.6804, 0.01, None),
    (1.0993, 0.2105, 1.497),
    (-30.7899, 0.0113, None),  # 10
    (0.7076, 0.6951, 1.7725),
    (0.3728, 0.2422, None),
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
