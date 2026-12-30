"""Telephoto lens, 8 elements, 279.2543 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (145.575, 17.5, 1.48747),  # 1
    (-253.984, 22.34, None),
    (-171.552, 7.0, 1.61669),
    (342.012, 1.4, None),
    (145.575, 8.0, 1.48747),  # 5
    (622.693, 104.0, None),
    (73.518, 12.75, 1.55413),
    (-73.518, 4.0, 1.6903),
    (-831.4, 5.0, None),
    (201.034, 4.0, 1.61669),  # 10
    (70.365, 10.4, None),
    (-154.315, 5.8, 1.7918),
    (-72.386, 7.2, None),
    (0.0, 9.55, None),
    (-49.563, 4.0, 1.65391),  # 15
    (-181.867, 69.29, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
