"""US12189107B2/example-6: microscope scan lens, 10 elements, 60 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.50004

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 52.7, None),  # 1
    (-23.3121, 8.0, 1.458504),
    (-83.9105, 7.0, 1.49782),
    (-38.1125, 8.0, None),
    (-416.3051, 9.0, 1.456),  # 5
    (-45.3519, 0.5, None),
    (161.0017, 11.0, 1.456),
    (-49.1879, 2.5, 1.720467),
    (-147.7998, 0.5, None),
    (48.8897, 8.5, 1.59319),  # 10
    (459.9026, 0.5, None),
    (48.2794, 6.5, 1.808095),
    (153.1202, 2.5, 1.738),
    (24.6361, 2.5, None),
    (24.89, 12.5, 1.456),  # 15
    (-61.8989, 2.5, 1.64),
    (28.8701, 30.2538, None),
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
