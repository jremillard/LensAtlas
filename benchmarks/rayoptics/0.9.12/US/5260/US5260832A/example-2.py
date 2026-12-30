"""Lithography lens for 436 nm, NA 0.18, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 436.0  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (427.197, 15.0, 1.57082),  # 1
    (147.578, 19.888, 1.62364),
    (0.0, 3.75, None),
    (156.4, 15.0, 1.62364),
    (95.679, 23.118, None),  # 5
    (-103.846, 15.0, 1.61529),
    (-90.413, 9.643, None),
    (-83.274, 27.219, 1.59953),
    (426.489, 43.157, 1.52613),
    (-159.199, 44.347, None),  # 10
    (825.646, 22.442, 1.63619),
    (-282.36, 1.25, None),
    (227.045, 31.218, 1.61529),
    (-749.008, 43.166, None),
    (184.718, 30.14, 1.52613),  # 15
    (-227.718, 15.0, 1.66362),
    (132.563, 121.146, None),
    (-101.157, 15.0, 1.58406),
    (875.0, 8.592, None),
    (-475.291, 20.0, 1.71221),  # 20
    (-214.958, 1.25, None),
    (167.754, 33.383, 1.54529),
    (-449.144, 1.25, None),
    (490.443, 21.25, 1.71221),
    (-847.568, 1.25, None),  # 25
    (269.443, 20.0, 1.71221),
    (0.0, 7.338, None),
    (-386.59, 15.0, 1.52613),
    (875.0, 11.61, None),
    (-208.684, 12.5, 1.52613),  # 30
    (0.0, 15.0, None),  # 31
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
