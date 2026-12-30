"""Fast objective of great length, f = 87.51 mm, F/1.86, with glass blocks between its two groups. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 99.97, None),  # 1
    (127.72, 17.3, 1.62),
    (-190.41, 1.2, None),
    (-137.74, 6.0, 1.79),
    (-325.46, 41.0, None),  # 5
    (0.0, 34.0, 1.52),
    (0.0, 34.0, 1.52),
    (0.0, 0.5, None),
    (57.05, 11.0, 1.69),
    (229.58, 0.5, None),  # 10
    (46.81, 12.0, 1.69),
    (204.62, 7.7, 1.77),
    (24.58, 4.0, None),
    (36.91, 9.3, 1.69),
    (-100.0, 2.4, None),  # 15
    (-56.03, 2.3, 1.58),
    (56.84, 5.4, None),
    (0.0, 3.2, 1.49),
    (0.0, 0.2, None),
    (0.0, 0.9, 1.51),  # 20
    (0.0, 0.03, None),  # 21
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
