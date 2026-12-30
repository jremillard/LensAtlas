"""Cinema projection lens, 60 mm, F/1.9, seven single lenses, for a curved film. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (60.583, 6.215, 1.68893),  # 1
    (-75.475, 0.8, None),
    (-55.307, 2.765, 1.71736),
    (-656.958, 0.2, None),
    (28.998, 6.912, 1.64),  # 5
    (-120.159, 0.2, None),
    (-608.478, 6.617, 1.6727),
    (19.868, 12.062, None),
    (-17.785, 2.556, 1.71736),
    (149.747, 1.0, None),  # 10
    (-184.302, 6.195, 1.7),
    (-25.205, 0.1, None),
    (64.146, 9.399, 1.7),
    (-47.864, 35.569, None),  # 14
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
