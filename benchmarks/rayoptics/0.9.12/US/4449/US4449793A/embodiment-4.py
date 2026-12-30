"""Camera lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (224.63, 15.5, 1.5182),  # 1
    (782.58, 0.41, None),
    (102.1, 9.96, 1.618),
    (54.75, 25.27, None),
    (103.88, 10.13, 1.618),  # 5
    (56.27, 18.61, None),
    (-512.0, 49.07, 1.8052),
    (-242.66, 8.0, None),
    (213.26, 13.39, 1.8052),
    (12908.22, 10.0, None),  # 10
    (-11793.84, 23.43, 1.7725),
    (-121.53, 1.02, None),
    (-172.62, 9.52, 1.8052),
    (160.26, 9.5, None),
    (-206.98, 4.5, 1.8052),  # 15
    (1369.49, 12.5, 1.7425),
    (-120.26, 10.0, None),
    (-375.5, 12.5, 1.6968),
    (-159.81, 0.6, None),
    (891.3, 17.0, 1.6968),  # 20
    (-197.77, 150.945411, None),  # 21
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
