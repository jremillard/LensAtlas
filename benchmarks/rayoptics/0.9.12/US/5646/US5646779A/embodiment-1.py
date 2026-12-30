"""Camera lens, 12 elements, 294 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (70.6476, 8.8, 1.4645),  # 1
    (823.9635, 0.1, None),
    (81.1328, 9.8, 1.49782),
    (-265.3947, 2.1, None),
    (-232.0774, 3.1, 1.7495),  # 5
    (335.5017, 17.7, None),
    (57.0005, 2.4, 1.6935),
    (26.0214, 11.2, 1.49782),
    (104.3768, 11.06595, None),
    (0.0, 3.5, 1.75692),  # 10
    (-57.4529, 1.5, 1.64),
    (40.283, 4.9, None),
    (-1346.3912, 3.2, 1.54814),
    (-52.6093, 1.5, 1.7481),
    (143.8299, 10.52519, None),  # 15
    (144.3037, 4.0, 1.4645),
    (-59.8882, 1.8, None),
    (-44.1039, 5.5, 1.80458),
    (-201.3022, 4.8, None),
    (-791.2906, 3.5, 1.69911),  # 20
    (-57.5793, 10.0, None),
    (0.0, 23.0, None),
    (0.0, 2.0, 1.5168),
    (0.0, 83.9589, None),  # 24
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
