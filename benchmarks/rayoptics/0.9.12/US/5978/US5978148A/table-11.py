"""Collimating lens and beam expander for a surveying laser. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 9  # not given in the patent
EPD = 0.54  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.51455),  # 1
    (0.0, 2.65, None),
    (-4.35, 1.8, 1.72623),
    (-3.476, 0.1, None),
    (-59.281, 1.8, 1.69065),  # 5
    (-6.913, 4.38, None),
    (178.091, 1.6, 1.79856),
    (9.253, 2.25, 1.49566),
    (-11.404, 20.0, None),
    (-226.334, 2.5, 1.83925),  # 10
    (41.595, 30.86, None),
    (302.15, 3.8, 1.49566),
    (-42.213, 100.0, None),  # 13
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
out["f_front"] = focal_length(build(ROWS[9:11]))
out["f_rear"] = focal_length(build(ROWS[11:13]))
out["f_collimator"] = focal_length(build(ROWS[0:9]))
print(json.dumps(out))
