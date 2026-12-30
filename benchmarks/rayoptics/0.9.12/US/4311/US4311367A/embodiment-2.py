"""Camera lens, 11 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (379.128, 17.122, 1.66557),  # 1
    (1977.151, 0.815, None),
    (203.113, 17.937, 1.713),
    (60.089, 13.657, None),
    (128.617, 5.3, 1.6968),  # 5
    (64.003, 15.083, None),
    (247.45, 26.906, 1.65844),
    (-2561.328, 0.408, None),
    (157.479, 4.484, 1.6968),
    (93.762, 8.969, None),  # 10
    (125.461, 31.39, 1.7495),
    (-933.541, 8.153, None),
    (-1844.376, 20.791, 1.56384),
    (-93.15, 19.16, None),
    (-114.145, 9.784, 1.74443),  # 15
    (-102.73, 3.261, 1.80518),
    (226.659, 5.137, None),
    (-696.014, 13.86, 1.7481),
    (-92.233, 8.153, None),
    (619.643, 15.083, 1.6968),  # 20
    (-186.5, 153.84, None),  # 21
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
