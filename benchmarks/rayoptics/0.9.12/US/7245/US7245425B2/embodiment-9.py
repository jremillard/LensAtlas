"""US7245425B2/embodiment-9: microscope objective, 10 elements, 10 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 13

ROWS = [  # radius (0 is flat), thickness, index
    (-13.216, 1.7, 1.5688),  # 1
    (15.375, 5.3, 1.6889),
    (-42.995, 10.9, None),
    (68.199, 1.8, 1.6126),
    (18.5, 9.0, 1.43385),  # 5
    (-14.392, 2.0, 1.8052),
    (-23.666, 0.1, None),
    (19.81, 8.5, 1.43385),
    (-19.81, 1.8, 1.6126),
    (45.0, 4.0, 1.569),  # 10
    (-37.0, 0.2, None),
    (15.102, 4.3, 1.569),
    (26.52, 0.1, None),
    (9.816, 7.4, 1.804),
    (7.603, 4.2, None),  # 15
    (0.0, 0.17, 1.523),
    (0.0, 0.0, None),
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
