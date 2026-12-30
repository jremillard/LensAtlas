"""Water immersion microscope objective, 25x, NA 1.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.36  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (27.2713, 3.8, 1.673),  # 1
    (-74.109, 7.2144, None),
    (23.5, 2.2003, 1.61336),
    (9.2205, 4.0132, None),
    (-6.1297, 2.1608, 1.741),  # 5
    (35.0452, 10.2751, 1.497),
    (-10.096, 1.2027, None),
    (26.2738, 1.9033, 1.72916),
    (11.2095, 9.8713, 1.43875),
    (-13.6516, 1.8974, 1.61336),  # 10
    (-53.4526, 0.5958, None),
    (18.9286, 5.3826, 1.43875),
    (0.0, 2.1075, 1.673),
    (13.5584, 7.9936, 1.497),
    (-35.866, 0.5476, None),  # 15
    (17.8511, 5.0, 1.56907),
    (-75.6448, 0.6255, None),
    (7.0345, 6.3714, 1.7725),
    (5.1557, 0.92, 1.45852),
    (0.0, 1.8048, 1.33422),  # 20
    (0.0, 0.3, 1.36),  # 21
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
