"""US5729382A/embodiment-17: eyepiece, 8 elements, 41.67 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.20869

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 25.0, None),  # 1: stop
    (-998.78475, 6.0, 1.816),
    (320.83665, 4.150449, 1.84666),
    (868.10816, 3.0, None),
    (88.56845, 7.538481, 1.7495),  # 5
    (-48.63474, 3.097683, None),
    (-37.08448, 6.0, 1.84666),
    (0.0, 60.0, 1.79952),
    (0.0, 11.0, 1.72916),
    (-63.87457, 0.5, None),  # 10
    (58.80763, 10.838736, 1.62041),
    (-498.24996, 0.5, None),
    (33.10588, 16.542474, 1.6425),
    (-79.65138, 8.237983, 1.84666),
    (18.22809, 8.84728, None),  # 15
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
