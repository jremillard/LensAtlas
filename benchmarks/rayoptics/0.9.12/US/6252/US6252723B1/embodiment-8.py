"""Endoscope objective with zoom, 5 elements, 1.83 to 2.13 mm, f/8.9 to 12.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.092  # no value depends on it

POSITIONS = {  # d9, d12, d21
    1: (0.2, 2.2, 0.083),
    2: (2.09, 0.31, 0.1605),
}


def rows(d9, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.38, 1.883),  # 1
        (1.06, 0.72, None),
        (0.0, 0.4, 1.52287),
        (0.0, 0.03, None),
        (0.0, 0.62, 1.514),  # 5
        (0.0, 0.05, None),
        (3.186, 1.51, 1.72916),
        (-2.366, 0.05, None),
        (0.0, d9, None),
        (0.0, 0.28, 1.59551),  # 10
        (2.92, 0.18, None),
        (0.0, d12, None),
        (0.0, -0.08, None),
        (4.296, 1.8, 1.72916),
        (-2.035, 0.32, 1.84666),  # 15
        (-5.875, 2.09, None),
        (0.0, 1.2, 1.51633),
        (0.0, 0.01, 1.56384),
        (0.0, 1.2, 1.53172),
        (0.0, 0.03, 1.56384),  # 20
        (0.0, d21, None),  # 21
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
print(json.dumps(out))
