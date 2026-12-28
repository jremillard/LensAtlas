"""US9664886B2/table-1: microscope tube lens, 7 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.5006

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 162.2, None),  # 1
    (63.8523, 9.3326, 1.497),
    (-1485.8995, 3.1666, None),
    (39.1423, 13.9864, 1.497),
    (-145.3496, 6.0, 1.51633),  # 5
    (26.8639, 20.2953, None),
    (-53.5928, 8.0905, 1.72047),
    (110.3106, 7.877, 1.43875),
    (-130.0, 14.8023, None),
    (-288.1082, 6.0, 1.59522),  # 10
    (-114.1428, 0.4703, None),
    (176.2945, 6.0, 1.85026),
    (-475.1754, 90.8598442, None),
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
