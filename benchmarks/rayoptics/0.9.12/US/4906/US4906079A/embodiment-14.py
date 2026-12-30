"""Zoom lens, 11 elements, 9.3127 to 26.144 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.47  # no value depends on it

POSITIONS = {  # d4, d8, d10, d27
    1: (0.6, 0.697, 16.541, 0.2429157),
    2: (9.3, 1.279, 7.259, 0.2426232),
    3: (16.507, 0.5, 0.832, 0.2424784),
}


def rows(d4, d8, d10, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (24.2862, 1.75, 1.84666),  # 1
        (19.3341, 0.7, None),
        (21.2814, 6.3, 1.6968),
        (243.9029, d4, None),
        (42.3398, 0.9, 1.6968),  # 5
        (8.9825, 4.2, None),
        (-21.9765, 1.0, 1.6968),
        (32.2503, d8, None),
        (21.3499, 2.6, 1.84666),
        (-194.8388, d10, None),  # 10
        (0.0, 2.5, None),
        (31.9542, 2.8, 1.7725),
        (-33.1146, 0.75, None),
        (-15.9754, 1.2, 1.84666),
        (-44.5166, 4.2974, None),  # 15
        (-75.925, 1.2, 1.84666),
        (32.822, 1.1, None),
        (929.0165, 2.7, 1.6968),
        (-25.4942, 0.15, None),
        (39.6975, 4.5, 1.6968),  # 20
        (-26.4889, 0.0, None),
        (25.8811, 2.5, 1.6968),
        (83.5812, 11.0, None),
        (0.0, 5.1, 1.54771),
        (0.0, 1.5, None),  # 25
        (0.0, 1.3, 1.51633),
        (0.0, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
