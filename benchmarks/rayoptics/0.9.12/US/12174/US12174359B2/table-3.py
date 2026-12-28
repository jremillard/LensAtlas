"""US12174359B2/table-3: microscope objective, 10 elements, 9.75 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 15.6

ROWS = [  # radius (0 is flat), thickness, index
    (18.357, 1.0, 1.737),  # 1
    (8.641, 4.5, 1.795),
    (12.46, 8.5, None),
    (-8.616, 1.1, 1.658),
    (86.078, 5.565, 1.487),  # 5
    (-13.7545, 0.15, None),
    (71.215, 6.46, 1.439),
    (-18.24, 0.15, None),
    (24.881, 8.079, 1.435),
    (-17.904, 1.0, 1.792),  # 10
    (94.176, 4.623, 1.435),
    (-25.682, 0.2, None),
    (14.747, 11.636, 1.46),
    (152.41, 0.2, None),
    (9.164, 8.2, 1.839),  # 15
    (6.281, 1.526, None),
    (0.0, 0.17, 1.525),
    (0.0, 0.01971, None),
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
print(json.dumps(out))
