"""Wide-angle zoom lens for a compact camera, 9 elements, 28.805 to 80.6363 mm, f/3.6 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d18
    1: (19.238, 9.5159, 15.8915),
    2: (10.5111, 6.3618, 30.0264),
    3: (1.92, 4.101, 58.558),
}


def rows(d4, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (158.6153, 1.408, 1.79668),  # 1
        (16.5253, 5.288, None),
        (20.832, 3.84, 1.80458),
        (32.821, d4, None),
        (36.8162, 3.456, 1.56883),  # 5
        (-67.7923, 2.56, None),
        (12.8474, 3.072, 1.6228),
        (44.9067, 0.896, None),
        (-106.2553, 1.024, 1.80458),
        (14.5488, 0.896, None),  # 10
        (26.1364, 3.968, 1.58144),
        (-12.1979, 1.28, 1.79668),
        (-21.2128, 0.64, None),
        (0.0, d14, None),
        (-43.2743, 2.56, 1.64831),  # 15
        (-17.4168, 3.956, None),
        (-12.0751, 1.536, 1.77279),
        (-54.0782, d18, None),  # 18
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
