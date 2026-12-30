"""Camera lens, 11 elements, 45.042 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d18, d26
    1: (11.1791, 2.5318),
    2: (12.4568, 2.531675),
    3: (15.3845, 2.532377),
    4: (23.5175, 2.534278),
    5: (34.4631, 2.539065),
}


def rows(d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (33.8021, 10.05, 1.71615),  # 1
        (238.628, 0.15, None),
        (24.4769, 4.265, 1.48915),
        (17.4158, 6.739, None),
        (-131.6, 3.122, 1.76167),  # 5
        (18.0712, 6.925, None),
        (-777.9072, 6.0, 1.48915),
        (26.127, 3.55, 1.85504),
        (0.0, 5.5, None),
        (0.0, 8.554, None),  # 10
        (-51.5023, 8.0, 1.48915),
        (-21.7746, 2.77, 1.72733),
        (-40.3016, 7.247, None),
        (-67.8304, 1.996, 1.81077),
        (54.5438, 6.45, 1.48915),  # 15
        (-34.3833, 0.15, None),
        (71.6619, 7.466, 1.49845),
        (-46.2821, d18, None),
        (59.3408, 7.224, 1.48915),
        (0.0, 2.7, None),  # 20
        (0.0, 5.26, None),
        (0.0, 47.0, 1.57124),
        (0.0, 1.0, 1.51825),
        (0.0, 2.91, None),
        (0.0, 0.9, 1.52736),  # 25
        (0.0, d26, None),  # 26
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
