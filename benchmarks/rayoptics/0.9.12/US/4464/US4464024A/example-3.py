"""Wide-angle lens of a microfilm reader for an image rotating prism, f/3.8, 23 times, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.44556, 0.0623, 1.64769),  # 1
    (-2.12113, 0.0315, None),
    (-0.69222, 0.0361, 1.74077),
    (0.52463, 0.0679, None),
    (-0.88101, 0.1638, 1.7859),  # 5
    (-0.48693, 0.0052, None),
    (1.27673, 0.1883, 1.7725),
    (-0.4693, 0.0497, 1.6668),
    (-7.41892, 0.2054, None),
    (2.13087, 0.0497, 1.53996),  # 10
    (0.67938, 0.52806, None),
    (0.0, 0.1162, 1.51633),
    (0.0, 0.0, None),  # 13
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
