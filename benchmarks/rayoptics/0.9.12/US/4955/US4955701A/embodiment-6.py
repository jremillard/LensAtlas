"""Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/9, magnification 0.5, f/9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 285.854  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (24.131, 4.03, 1.717),  # 1
    (-104.546, 0.41, None),
    (-87.226, 1.3, 1.65412),
    (20.525, 0.39, None),
    (34.292, 1.56, 1.744),  # 5
    (45.442, 11.11, None),
    (-32.727, 2.0, 1.744),
    (-21.386, 0.42, None),
    (-17.515, 1.58, 1.65412),
    (125.633, 0.3, None),  # 10
    (137.438, 4.23, 1.717),
    (-25.635, 137.2052, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
