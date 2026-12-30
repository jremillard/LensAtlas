"""Transfer lens of a cockpit display, 10 elements, f/0.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-905.791, 4.83, 1.7847),  # 1
    (168.061, 24.071, None),
    (1054.997, 38.629, 1.717),
    (-156.684, 153.448, None),
    (868.056, 5.154, 1.7847),  # 5
    (227.555, 58.671, 1.62041),
    (-227.555, 0.685, None),
    (252.369, 6.196, 1.7847),
    (132.8, 55.381, 1.5168),
    (713.657, 0.685, None),  # 10
    (135.484, 40.165, 1.717),
    (258.938, 90.166, None),
    (258.938, 14.476, 1.7847),
    (512.981, 52.894, None),
    (-97.355, 6.58, 1.60562),  # 15
    (-158.573, 31.748, None),
    (-97.355, 7.293, 1.60562),
    (-158.573, 177.498, None),  # 18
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
