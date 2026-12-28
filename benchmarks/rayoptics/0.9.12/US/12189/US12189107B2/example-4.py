"""US12189107B2/example-4: microscope scan lens, 9 elements, 60 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.49999

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 53.4, None),  # 1
    (-25.0242, 12.5, 1.5168),
    (-54.1369, 6.0, None),
    (-640.8906, 9.5, 1.456),
    (-41.7085, 0.5, None),  # 5
    (178.2157, 12.5, 1.49782),
    (-42.4059, 2.7, 1.720467),
    (-108.8746, 0.2, None),
    (56.5598, 8.5, 1.59319),
    (-1309.3827, 0.2, None),  # 10
    (47.411, 7.5, 1.808095),
    (240.8185, 3.0, 1.738),
    (21.5861, 2.0, None),
    (21.7736, 14.5, 1.456),
    (-57.1461, 2.5, 1.6516),  # 15
    (31.4253, 30.5716, None),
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
