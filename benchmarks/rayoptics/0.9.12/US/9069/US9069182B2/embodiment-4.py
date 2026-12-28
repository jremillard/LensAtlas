"""US9069182B2/embodiment-4: microscope tube lens, 6 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.5

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 162.0, None),  # 1
    (116.972, 10.0, 1.48749),
    (-118.186, 1.0, None),
    (36.021, 9.42, 1.497),
    (-192.959, 8.0, 1.51633),  # 5
    (26.873, 9.424, None),
    (-56.018, 4.54, 1.65412),
    (-1290.068, 38.518, None),
    (165.079, 6.76, 1.7725),
    (-90.99, 7.23, 1.71736),  # 10
    (-237.346, 107.572, None),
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
