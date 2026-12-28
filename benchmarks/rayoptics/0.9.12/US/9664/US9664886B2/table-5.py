"""US9664886B2/table-5: microscope tube lens, 7 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.5025

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 222.2, None),  # 1
    (117.8297, 9.5763, 1.43875),
    (-49640.0, 3.6719, None),
    (59.5431, 13.9171, 1.618),
    (233.3093, 6.0, 1.51633),  # 5
    (42.9641, 21.3163, None),
    (-78.9796, 8.1503, 1.72047),
    (-2823.7449, 7.9336, 1.43875),
    (-65.9063, 14.9811, None),
    (-282.8478, 6.0675, 1.497),  # 10
    (-161.8049, 0.7369, None),
    (152.7821, 28.6118, 1.83481),
    (328.6289, 105.075038, None),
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
