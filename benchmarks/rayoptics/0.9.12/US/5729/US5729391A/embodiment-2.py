"""US5729391A/embodiment-2: microscope objective, 10 elements, 10 mm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15

ROWS = [  # radius (0 is flat), thickness, index
    (-13.3198, 2.1, 1.52682),  # 1
    (30.036, 5.15, 1.72342),
    (-25.703, 16.1, None),
    (-79.429, 1.4, 1.52682),
    (31.88, 7.0, 1.43388),  # 5
    (-15.2012, 1.7, 1.67162),
    (-26.409, 0.15, None),
    (19.6043, 7.0, 1.43388),
    (-21.8002, 1.2, 1.67162),
    (60.92, 0.15, None),  # 10
    (25.666, 3.5, 1.49782),
    (-129.288, 0.3, None),
    (13.13, 5.4, 1.49782),
    (36.911, 0.15, None),
    (8.7301, 8.95, 1.6935),  # 15
    (4.7705, 1.24, None),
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
