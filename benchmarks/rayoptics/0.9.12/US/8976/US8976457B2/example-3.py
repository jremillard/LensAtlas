"""Projection zoom lens, 18 elements, 65.548 to 43.698 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d18, d22, d43
    1: (39.061, 16.548, 1.021, 98.0, 0.417),
    2: (43.292, 61.238, 0.5, 49.601, 0.179),
    3: (48.376, 100.913, 2.341, 3.0, 0.676),
}


def rows(d9, d14, d18, d22, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, None),  # 1
        (191.318, 10.528, 1.5168),
        (126262.626, 0.3, None),
        (154.634, 6.12, 1.497),
        (74.219, 14.025, None),  # 5
        (468.579, 5.157, 1.497),
        (87.554, 16.518, None),
        (-138.962, 6.306, 1.59282),
        (155.794, d9, None),
        (-1131.9, 6.383, 1.84666),  # 10
        (131.853, 2.066, None),
        (139.717, 15.827, 1.80099),
        (-135.764, 34.31, None),
        (0.0, d14, None),
        (-84.368, 5.425, 1.53995),  # 15
        (184.221, 3.405, None),
        (330.886, 9.46, 1.43875),
        (-121.91, d18, None),
        (207.762, 8.103, 1.43875),
        (-220.211, 0.2, None),  # 20
        (-779.733, 6.856, 1.43875),
        (-114.424, d22, None),
        (0.0, 4.867, None),
        (-180.606, 3.212, 1.497),
        (92.182, 18.438, None),  # 25
        (114.364, 7.267, 1.883),
        (-328.344, 51.752, None),
        (-75.101, 4.127, 1.883),
        (119.63, 3.255, None),
        (207.873, 8.706, 1.43875),  # 30
        (-89.615, 6.69, None),
        (159.717, 13.247, 1.497),
        (-73.589, 0.7, None),
        (432.852, 3.903, 1.744),
        (70.472, 2.581, None),  # 35
        (76.59, 10.26, 1.497),
        (-559.688, 0.7, None),
        (119.198, 6.208, 1.497),
        (13206.55, 19.0, None),
        (0.0, 116.5, 1.5168),  # 40
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),
        (0.0, d43, None),  # 43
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
