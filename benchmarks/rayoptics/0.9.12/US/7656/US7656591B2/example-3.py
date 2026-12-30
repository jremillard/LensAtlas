"""Camera lens, 8 elements, 41.2 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d17
    1: (1.01, 7.01, 55.997767),
    2: (6.66, 1.36, 76.550287),
}


def rows(d4, d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (45.878, 2.5, 1.7725),  # 1
        (26.109, 6.5, None),
        (137.175, 3.8, 1.75692),
        (1000.0, d4, None),
        (85.239, 2.0, 1.49782),  # 5
        (24.833, 17.0, None),
        (51.763, 5.0, 1.816),
        (149.355, d8, None),
        (74.6, 5.0, 1.72916),
        (-50.076, 3.0, None),  # 10
        (0.0, 4.0, None),
        (-30.599, 9.3, 1.72825),
        (63.406, 2.0, None),
        (-143.413, 3.5, 1.603),
        (-28.542, 0.1, None),  # 15
        (-465.372, 3.5, 1.7725),
        (-53.935, d17, None),  # 17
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
