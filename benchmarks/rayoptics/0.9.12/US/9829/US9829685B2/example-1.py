"""Camera lens, 13 elements, 82.5 mm, f/1.829. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8
    1: (3.831, 11.874),
    2: (13.705, 2.0),
}


def rows(d5, d8):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (136.9943, 3.949, 1.83481),  # 1
        (-1343.8273, 0.2, None),
        (50.9586, 8.245, 1.437),
        (-151.4848, 1.5, 1.84666),
        (-2724.2546, d5, None),  # 5
        (-110.3115, 2.8, 1.84666),
        (-64.832, 1.5, 1.5168),
        (40.7708, d8, None),
        (35.1699, 7.463, 1.83481),
        (-309.4906, 0.2, None),  # 10
        (123.5636, 5.324, 1.497),
        (-52.4842, 1.3, 1.64769),
        (22.4308, 9.198, None),
        (0.0, 1.5, None),
        (475.3063, 1.0, 1.6727),  # 15
        (102.2144, 1.016, None),
        (63.379, 2.9, 1.72916),
        (792.0189, 4.876, None),
        (-24.9593, 1.5, 1.64769),
        (181.2022, 6.0, 1.83481),  # 20
        (-35.717, 1.236, None),
        (-203.9183, 3.0, 1.95375),
        (-70.4915, 40.387, None),
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 25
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
