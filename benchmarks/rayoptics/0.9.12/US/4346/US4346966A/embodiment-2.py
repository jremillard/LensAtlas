"""Camera lens, 10 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (173.0, 41.09, 1.5168),  # 1
    (115.15, 60.83, None),
    (130.87, 9.85, 1.6204),
    (73.97, 31.19, None),
    (4784.46, 16.6, 1.671),  # 5
    (-373.71, 0.99, None),
    (88.96, 8.1, 1.6204),
    (46.72, 36.46, None),
    (197.83, 19.38, 1.67),
    (-46.47, 20.0, 1.5657),  # 10
    (-232.55, 18.21, None),
    (5561.43, 19.43, 1.6204),
    (-96.51, 8.39, 1.7618),
    (181.44, 10.64, None),
    (-175.92, 9.65, 1.708),  # 15
    (-78.61, 0.69, None),
    (734.01, 11.33, 1.6214),
    (-161.4, 151.922904, None),  # 18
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
