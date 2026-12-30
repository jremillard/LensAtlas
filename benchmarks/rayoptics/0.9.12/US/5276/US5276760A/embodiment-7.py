"""Zoom lens, 12 elements, -124.214 to 3.767 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.19  # no value depends on it

POSITIONS = {  # d15, d18, d21, d36
    1: (2.975, 1.641, 13.085, 0.929852),
    2: (0.535, 8.132, 9.034, 0.934269),
    3: (3.036, 12.178, 2.487, 0.94605),
}


def rows(d15, d18, d21, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4607, 1.51633),  # 1
        (0.0, 0.7259, None),
        (0.0, 0.3041, 1.51633),
        (0.0, 0.2488, 1.54869),
        (0.0, 0.0553, None),  # 5
        (-55.933, 0.9215, 1.51823),
        (-3.0409, 0.2857, None),
        (5.2543, 1.0136, 1.6223),
        (-5.2543, 0.5068, None),
        (-6.654, 0.8201, 1.74),  # 10
        (2.2152, 1.6771, 1.53256),
        (-8.8508, 2.1839, None),
        (-17.2778, 1.3638, 1.53256),
        (-5.1621, 0.4515, None),
        (0.0, d15, None),  # 15
        (14.9759, 3.5846, 1.51633),
        (-14.9759, 1.843, 1.5927),
        (0.0, d18, None),
        (-50.0871, 0.9215, 1.6968),
        (3.8131, 1.3822, 1.834),  # 20
        (7.135, d21, None),
        (0.0, 0.4118, None),
        (75.3209, 1.3822, 1.50137),
        (-14.8764, 0.2764, None),
        (26.5985, 2.3037, 1.72),  # 25
        (-9.3973, 0.645, 1.7495),
        (51.907, 15.7325, None),
        (0.0, 1.3822, None),
        (0.0, 21.9773, 1.54869),
        (0.0, 0.0921, None),  # 30
        (0.0, 0.9215, 1.52287),
        (0.0, 5.4367, None),
        (0.0, 1.3822, 1.51633),
        (0.0, 10.0349, None),
        (0.0, 0.3686, 1.51633),  # 35
        (0.0, d36, None),  # 36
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
