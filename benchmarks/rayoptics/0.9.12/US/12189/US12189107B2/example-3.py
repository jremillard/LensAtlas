"""US12189107B2/example-3: microscope scan lens, 9 elements, 60 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.50006

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 53.35, None),  # 1
    (-25.0182, 10.0, 1.5168),
    (-53.7878, 8.5, None),
    (-504.7816, 9.0, 1.49782),
    (-41.7126, 0.5, None),  # 5
    (224.3104, 12.5, 1.49782),
    (-41.0225, 2.7, 1.720467),
    (-116.3799, 0.2, None),
    (56.0783, 9.0, 1.59319),
    (-582.1135, 0.2, None),  # 10
    (45.7256, 7.0, 1.808095),
    (179.3373, 3.0, 1.738),
    (21.6575, 2.0, None),
    (21.7592, 14.5, 1.456),
    (-50.7847, 2.5, 1.64),  # 15
    (30.2698, 30.3911, None),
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
