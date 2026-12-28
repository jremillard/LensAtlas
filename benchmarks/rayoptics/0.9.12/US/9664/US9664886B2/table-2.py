"""US9664886B2/table-2: microscope tube lens, 7 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.5002

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 162.2, None),  # 1
    (120.7472, 13.1775, 1.43875),
    (-163.0581, 9.7301, None),
    (41.4285, 14.5537, 1.497),
    (50.0, 6.4656, 1.51742),  # 5
    (30.8345, 10.7507, None),
    (-53.095, 8.117, 1.8),
    (-187.8877, 7.8669, 1.43875),
    (-124.275, 14.613, None),
    (-252.1032, 5.947, 1.59522),  # 10
    (-78.0578, 0.6331, None),
    (351.1311, 6.0, 1.85026),
    (-2039.4189, 107.0890528, None),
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
