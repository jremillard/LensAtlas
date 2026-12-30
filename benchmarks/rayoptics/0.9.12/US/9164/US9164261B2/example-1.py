"""Camera lens, 15 elements, 1 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5.600183, 0.4042, 1.51633),  # 1
    (35.792879, 0.0085, None),
    (2.403558, 0.1024, 1.85026),
    (1.239689, 0.3099, None),
    (3.025693, 0.0808, 1.84666),  # 5
    (1.273261, 0.3711, None),
    (-4.445421, 0.0808, 1.62041),
    (2.332049, 0.1228, None),
    (4.107706, 1.7626, 1.68893),
    (-3.702201, 0.1561, None),  # 10
    (2.19415, 0.0737, 1.48749),
    (3.552393, 0.1561, None),
    (4.578686, 0.6465, 1.51633),
    (2147.483648, 0.1888, None),
    (0.0, 0.2694, None),  # 15
    (-1.391491, 0.0885, 1.804),
    (2.044073, 0.3734, 1.62004),
    (-1.630268, 0.0108, None),
    (2.215166, 0.322, 1.497),
    (-2.265067, 0.3568, None),  # 20
    (1.399844, 0.3988, 1.497),
    (-2.071879, 0.0566, 1.834),
    (-12.803637, 0.1183, None),
    (2.237745, 0.0637, 1.80518),
    (0.975693, 0.0931, None),  # 25
    (1.642177, 0.5306, 1.58913),
    (-1.07296, 0.0636, 1.8044),
    (133.449185, 0.2694, None),
    (0.0, 0.1239, 1.51633),
    (0.0, 0.9819, None),  # 30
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
