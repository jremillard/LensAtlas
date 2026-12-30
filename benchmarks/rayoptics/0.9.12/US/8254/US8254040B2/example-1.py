"""Fisheye lens, 5 elements, 174 degrees, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.074  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (11.505, 0.825, 1.77),  # 1
    (2.466, 1.678, None),
    (7.052, 0.5, 1.52),
    (2.33, 1.92, None),
    (3.878, 1.18, 1.84),  # 5
    (37.211, 1.137, None),
    (0.0, 0.15, None),
    (3.886, 1.959, 1.786),
    (-2.775, 0.228, None),
    (-1.993, 0.325, 1.92),  # 10
    (-3.128, 0.803, None),
    (0.0, 0.3, 1.516),
    (0.0, 1.22732, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
