"""US9664886B2/table-3: microscope tube lens, 7 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.5142

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 162.0987, None),  # 1
    (96.8617, 8.2794, 1.497),
    (697.1144, 2.9741, None),
    (41.59, 14.0615, 1.497),
    (283.4336, 6.0, 1.51633),  # 5
    (31.9707, 20.3068, None),
    (-62.9229, 8.0051, 1.74951),
    (-920.5505, 7.7895, 1.43875),
    (-64.3308, 14.6329, None),
    (-283.2239, 5.8629, 1.59522),  # 10
    (-108.4929, 0.1694, None),
    (97.7459, 15.286, 1.85026),
    (136.8257, 110.782381, None),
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
