"""Camera lens, 13 elements, 10.7 to 25 mm, f/2.8 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.54  # no value depends on it

POSITIONS = {  # d7, d12, d24
    1: (13.0499, 3.7591, 12.66094),
    2: (8.5994, 8.1989, 12.76852),
    3: (3.8037, 12.9857, 12.17392),
}


def rows(d7, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (15625.0, 2.5, 1.7918),  # 1
        (59.8766540926, 8.4, 1.6229),
        (-184.5018450185, 0.2, None),
        (45.9770114943, 5.9, 1.6229),
        (203.4587995931, 0.2, None),  # 5
        (27.7015983822, 5.1, 1.694),
        (68.3200109312, d7, None),
        (0.0, 1.2, 1.694),
        (7.7893146182, 4.3, None),
        (-22.9510454201, 3.1, 1.7918),  # 10
        (-8.6771660376, 1.0, 1.6229),
        (-136.761487965, d12, None),
        (0.0, 3.5, None),
        (-114.8633126579, 1.4, 1.6229),
        (-18.063583815, 5.7716, None),  # 15
        (-140.924464487, 3.3, 1.7923),
        (-7.6289870994, 1.0, 1.7918),
        (-32.0061451799, 4.8592, None),
        (0.0, 1.0, 1.5187),
        (0.0, 3.0, None),  # 20
        (106.0332944545, 3.0, 1.6229),
        (-56.7279328341, 0.2, None),
        (25.5036980362, 3.0, 1.6229),
        (138.3317194633, d24, None),  # 24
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
