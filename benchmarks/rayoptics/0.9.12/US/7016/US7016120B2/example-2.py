"""Camera lens, 15 elements, 20.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (139.24, 6.3, 1.69104),
    (-530.88, 7.5, None),
    (60.866, 2.8, 1.54817),
    (25.667, 10.0, None),  # 5
    (82.343, 2.75, 1.48751),
    (20.388, 10.0, 1.80527),
    (30.505, 12.83, None),
    (-29.854, 2.6, 1.80527),
    (-392.42, 4.002, None),  # 10
    (-83.536, 8.95, 1.48751),
    (-47.657, 0.25, None),
    (87.852, 8.2, 1.71304),
    (-49.403, 2.6, 1.67277),
    (33.497, 6.63, None),  # 15
    (57.461, 5.5, 1.78481),
    (-128.64, 18.588, None),
    (0.0, 20.39, None),
    (-51.955, 2.6, 1.69104),
    (165.48, 7.0, 1.49702),  # 20
    (-35.227, 0.8, None),
    (1295.7, 3.3, 1.74956),
    (52.708, 6.4, 1.49702),
    (-89.125, 0.3, None),
    (58.294, 6.4, 1.49702),  # 25
    (-137.25, 0.15, None),
    (37.314, 5.0, 1.51682),
    (139.24, 1.7, None),
    (0.0, 7.6, None),
    (0.0, 33.0, 1.60863),  # 30
    (0.0, 13.2, 1.51682),
    (0.0, 0.86, None),
    (0.0, 1.0, None),
    (0.0, 0.011799, None),  # 34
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
