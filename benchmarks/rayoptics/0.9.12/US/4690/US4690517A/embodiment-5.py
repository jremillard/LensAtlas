"""Wide-angle lens, 12 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (193.628, 27.451, 1.59319),  # 1
    (495.588, 0.49, None),
    (134.804, 6.373, 1.7495),
    (53.431, 19.608, None),
    (94.608, 6.373, 1.717),  # 5
    (50.49, 18.627, None),
    (377.451, 17.157, 1.74443),
    (53.922, 32.353, 1.62606),
    (0.0, 0.49, None),
    (168.137, 4.902, 1.6935),  # 10
    (72.549, 17.157, 1.68893),
    (-514.706, 5.882, None),
    (-500.351, 11.765, 1.56384),
    (-76.961, 17.157, None),
    (-100.0, 20.098, 1.7481),  # 15
    (-75.0, 5.392, 1.78472),
    (248.53, 3.922, None),
    (-392.157, 11.275, 1.67025),
    (-90.686, 0.49, None),
    (357.843, 13.235, 1.56384),  # 20
    (-132.401, 186.05523, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
