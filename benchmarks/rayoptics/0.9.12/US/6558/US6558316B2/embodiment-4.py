"""Endoscope objective, 5 elements, 0.95018 mm, f/4.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.048  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.95),  # 1
    (0.7412, 0.41, None),
    (0.0, 0.4, 1.52287),
    (0.0, 0.0589, None),
    (3.163, 1.356, 1.8061),  # 5
    (-1.662, 0.2545, None),
    (0.0, 0.03, None),
    (0.0, 1.0, 1.494),
    (0.0, 0.0687, None),
    (2.2215, 1.16, 1.72916),  # 10
    (-1.232, 0.2187, 1.92286),
    (0.0, 0.4787, None),
    (2.9114, 0.8, 1.51633),
    (0.0, 0.01, 1.51),
    (0.0, 0.4, 1.6109),  # 15
    (0.0, 0.01, 1.52),
    (0.0, 0.02, None),  # 17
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
