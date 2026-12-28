"""US9069182B2/embodiment-8: microscope tube lens, 6 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.5002

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 212.0, None),  # 1
    (51.743, 11.0, 1.56907),
    (-354.9474, 1.0, None),
    (68.456, 8.9, 1.43875),
    (0.0, 9.5, 1.72916),  # 5
    (40.114, 15.678, None),
    (-34.85, 5.0, 1.6134),
    (-74.841, 33.902, None),
    (128.699, 8.05, 1.741),
    (-91.221, 1.275, None),  # 10
    (-64.759, 4.8, 1.72151),
    (-117.308, 105.895, None),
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
