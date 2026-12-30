"""Zoom lens, 9 elements, 36 to 78.799 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (10.8394, 9.240276),
    2: (4.8954, 27.438775),
    3: (1.4954, 50.223858),
}


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (28.736, 3.3, 1.77279),  # 1
        (54.611, 2.0, None),
        (-26.717, 4.0, 1.79631),
        (108.044, 8.0, 1.62374),
        (-111.993, 0.1, None),  # 5
        (36.746, 4.0, 1.66755),
        (-9.551, 2.0, 1.79504),
        (-24.926, 1.489, None),
        (-286.558, 1.2, 1.67003),
        (-46.478, d10, None),  # 10
        (-40.38, 3.0, 1.79504),
        (-15.986, 0.8, None),
        (-18.789, 1.2, 1.834),
        (-44.492, 3.5, None),
        (-12.981, 1.3, 1.834),  # 15
        (-51.24, d16, None),  # 16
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
