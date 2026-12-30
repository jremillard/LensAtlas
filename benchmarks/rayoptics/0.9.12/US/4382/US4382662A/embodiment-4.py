"""Camera lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (416.01, 14.0, 1.6935),  # 1
    (1858.46, 0.4, None),
    (116.58, 6.8, 1.5182),
    (50.46, 24.07, None),
    (111.94, 6.48, 1.5182),  # 5
    (56.91, 18.08, None),
    (497.66, 47.54, 1.8052),
    (-909.71, 10.5, None),
    (189.68, 9.0, 1.8052),
    (300.52, 10.0, None),  # 10
    (230.5, 18.5, 1.807),
    (-118.65, 1.0, None),
    (-154.24, 8.1, 1.8052),
    (132.2, 8.84, None),
    (-254.24, 8.2, 1.6968),  # 15
    (-111.88, 0.4, None),
    (-354.22, 4.4, 1.8052),
    (1016.63, 13.0, 1.7725),
    (-150.77, 0.4, None),
    (-2201.97, 10.2, 1.6968),  # 20
    (-203.79, 151.942506, None),  # 21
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
