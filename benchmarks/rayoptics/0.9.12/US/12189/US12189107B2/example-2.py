"""US12189107B2/example-2: microscope scan lens, 10 elements, 60 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.50012

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 53.55, None),  # 1
    (-23.8529, 12.0, 1.5168),
    (-77.8908, 8.0, 1.49782),
    (-36.0676, 3.5, None),
    (141.3954, 9.5, 1.49782),  # 5
    (-65.6628, 2.0, None),
    (117.4037, 10.5, 1.456),
    (-56.5472, 2.5, 1.720467),
    (0.0, 0.2, None),
    (53.4466, 8.0, 1.59319),  # 10
    (2062.1589, 0.2, None),
    (47.5676, 6.5, 1.808095),
    (213.568, 2.5, 1.738),
    (25.4452, 2.5, None),
    (28.1569, 12.0, 1.456),  # 15
    (-51.3695, 2.5, 1.64),
    (32.6237, 30.313, None),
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
