"""US9664886B2/table-8: microscope tube lens, 7 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.4988

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 162.2, None),  # 1
    (89.9591, 23.7981, 1.497),
    (158.2414, 1.0, None),
    (50.3216, 18.0151, 1.497),
    (-95.0291, 23.0142, 1.51633),  # 5
    (32.3459, 10.4065, None),
    (-49.5543, 6.4182, 1.72047),
    (99.1751, 5.5, 1.43875),
    (-93.5214, 1.0, None),
    (-132.5229, 4.246, 1.59522),  # 10
    (-51.027, 1.0, None),
    (65.2304, 20.0785, 1.85026),
    (180.1594, 101.935897, None),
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
