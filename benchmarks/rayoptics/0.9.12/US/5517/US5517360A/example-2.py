"""US5517360A/example-2: microscope objective, 14 elements, 3 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.4

ROWS = [  # radius (0 is flat), thickness, index
    (8.5494, 6.7611, 1.80518),  # 1
    (0.0, 2.0626, 1.74),
    (3.3876, 3.2, None),
    (-3.0966, 1.0, 1.6445),
    (7.8434, 5.7117, 1.618),  # 5
    (-7.3814, 0.15, None),
    (-676.3617, 3.1, 1.43875),
    (-9.6642, 0.3, None),
    (39.1279, 1.1, 1.74),
    (14.2468, 6.5, 1.43875),  # 10
    (-6.6345, 1.0, 1.6765),
    (-23.3833, 0.15, None),
    (17.78, 4.4, 1.43875),
    (-14.171, 1.0, 1.6134),
    (11.1093, 5.3, 1.497),  # 15
    (-11.2374, 0.3, None),
    (10.369, 2.1703, 1.56907),
    (52.2796, 0.1, None),
    (3.2023, 3.84, 1.883),
    (1.6667, 0.6, 1.51633),  # 20
    (0.0, 0.14, 1.51548),
    (0.0, 0.17, 1.521),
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
