"""Camera lens, 15 elements, 160.019 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d16, d17, d22, d28
    1: (1.43518, 26.05596, 29.17815, 2.24602, 37.29034),
    2: (13.21354, 14.2776, 15.21786, 16.20631, 37.42219),
    3: (25.04256, 2.44858, 5.25829, 26.16588, 37.29068),
}


def rows(d11, d16, d17, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (189.3966, 11.5, 1.603),  # 1
        (-256.557, 0.2182, None),
        (66.3234, 14.0, 1.456),
        (488.9346, 2.5, None),
        (-800.0, 3.5, 1.85026),  # 5
        (181.6514, 7.0, None),
        (76.7085, 7.0, 1.49782),
        (477.4907, 0.1, None),
        (44.6509, 2.8004, 1.788),
        (27.8882, 11.5, 1.456),  # 10
        (140.9438, d11, None),
        (177.9173, 2.2404, 1.67),
        (37.647, 4.5, None),
        (-235.9017, 2.1603, 1.696797),
        (29.158, 4.4442, 1.84666),  # 15
        (58.5189, d16, None),
        (0.0, d17, None),
        (84.6544, 4.5, 1.49782),
        (-66.7276, 0.2182, None),
        (56.2011, 8.0, 1.49782),  # 20
        (-43.4875, 1.4402, 1.7495),
        (-113.1902, d22, None),
        (-88.9707, 2.0, 1.6727),
        (38.1868, 5.0, None),
        (53.0515, 10.0, 1.801),  # 25
        (-43.0712, 0.5, None),
        (-45.8497, 1.6003, 1.603),
        (76.3227, d28, None),  # 28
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
