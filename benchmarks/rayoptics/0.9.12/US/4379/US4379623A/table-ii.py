"""US4379623A/table-ii: microscope objective, 10 elements, 4.563 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.3008

ROWS = [  # radius (0 is flat), thickness, index
    (37.5, 1.3, 1.523),  # 1
    (7.599, 2.0, 1.785),
    (8.388, 3.9, None),
    (10.9, 1.3, 1.699),
    (6.707, 4.0, 1.487),  # 5
    (-5.603, 1.3, 1.517),
    (-56.403, 5.9, None),
    (9.015, 3.4, 1.487),
    (-6.538, 1.3, 1.517),
    (0.0, 0.57, None),  # 10
    (4.8, 3.3, 1.487),
    (-12.936, 1.2, 1.523),
    (12.57, 0.182, None),
    (2.518, 2.3, 1.786),
    (2.157, 0.41048, None),  # 15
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
