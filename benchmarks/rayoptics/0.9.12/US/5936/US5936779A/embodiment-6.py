"""Camera lens, 11 elements, 44.95 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-1375.2494, 3.926, 1.73234),  # 1
    (-64.881, 0.15, None),
    (24.1112, 4.5, 1.48915),
    (15.7678, 4.796, None),
    (-25.4624, 3.871, 1.67158),  # 5
    (33.7979, 3.712, None),
    (40.242, 3.5, 1.85504),
    (-48.6363, 1.256, None),
    (0.0, 4.141, None),
    (-28.8331, 7.567, 1.48915),  # 10
    (-14.4272, 4.14, 1.63004),
    (-23.0141, 9.019, None),
    (-29.3072, 3.65, 1.80642),
    (65.4608, 8.666, 1.48915),
    (-28.5943, 11.509, None),  # 15
    (144.8802, 10.147, 1.48915),
    (-29.063, 2.0, 1.58566),
    (-49.0875, 1.5, None),
    (70.6074, 4.0, 1.48915),
    (-880.8777, 1.8, None),  # 20
    (0.0, 2.0, 1.51825),
    (0.0, 2.0, None),
    (0.0, 18.0, 1.51825),
    (0.0, 4.0, None),
    (0.0, 55.0, 1.58566),  # 25
    (0.0, 1.0, None),
    (0.0, 10.0, 1.51825),
    (0.0, 1.136832, None),  # 28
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
