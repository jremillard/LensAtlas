"""US5739958A/embodiment-7: microscope objective, 13 elements, 3 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.2

ROWS = [  # radius (0 is flat), thickness, index
    (96.2784, 2.0, 1.80518),  # 1
    (-4.389, 1.0, 1.6765),
    (8.7565, 3.5523, None),
    (-2.8095, 3.1409, 1.50847),
    (8.3944, 6.4526, 1.497),  # 5
    (-7.033, 0.2, None),
    (23.3004, 1.0, 1.7865),
    (9.4265, 4.8, 1.43875),
    (-10.6729, 1.5, None),
    (-10.3141, 1.1, 1.6134),  # 10
    (-18.8671, 1.985, None),
    (15.8673, 3.3, 1.497),
    (-28.9861, 1.0, 1.6134),
    (17.5712, 2.7, 1.43875),
    (-95.4796, 2.4631, None),  # 15
    (8.9897, 4.5, 1.43875),
    (-15.9784, 1.0, 1.6445),
    (-61.8844, 0.2, None),
    (5.4525, 2.0003, 1.7865),
    (11.6223, 3.28, None),  # 20
    (0.0, 1.2, 1.59108),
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
