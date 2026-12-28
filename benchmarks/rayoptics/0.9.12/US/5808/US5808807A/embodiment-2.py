"""US5808807A/embodiment-2: microscope objective, 6 elements, 10 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8

ROWS = [  # radius (0 is flat), thickness, index
    (13.086, 1.0, 1.8046),  # 1
    (10.165, 13.226, None),
    (12.824, 1.5, 1.8607),
    (20.655, 17.02, None),
    (17.794, 2.5, 1.62),  # 5
    (-8.402, 2.5, 1.8046),
    (8.5, 6.0, 1.7276),
    (-27.195, 2.147, None),
    (4.909, 5.923, 1.7529),
    (4.087, 1.12, None),  # 10
    (0.0, 0.17, 1.5222),
    (0.0, 0.10076, None),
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
