"""Camera lens, 13 elements, 84.364 mm, f/1.837. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (79.2235, 6.2, 2.001),  # 1
    (1170.2397, 0.889, None),
    (51.6042, 6.815, 1.437),
    (-349.4146, 1.5, 1.834),
    (112.9108, 3.159, None),  # 5
    (3491.9755, 1.5, 1.56732),
    (39.3633, 9.122, None),
    (37.8437, 5.08, 1.881),
    (134.6845, 0.2, None),
    (81.031, 1.3, 1.71736),  # 10
    (23.7894, 7.64, 1.497),
    (-1512.1806, 1.484, None),
    (209.5332, 1.2, 1.61293),
    (27.2973, 5.215, None),
    (0.0, 4.2, None),  # 15
    (71.1439, 2.7, 1.83481),
    (-1255.7332, 0.5, None),
    (-1519.4218, 0.8, 1.62004),
    (66.9349, 5.385, None),
    (-28.809, 1.0, 1.71736),  # 20
    (86.379, 7.301, 1.91082),
    (-41.7351, 0.2, None),
    (-13463.9676, 4.618, 2.001),
    (-79.6376, 42.294, None),
    (0.0, 2.0, 1.5168),  # 25
    (0.0, 1.0, None),  # 26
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
