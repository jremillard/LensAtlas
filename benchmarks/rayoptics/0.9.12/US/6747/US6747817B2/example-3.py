"""Camera lens, 11 elements, 51 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d17, d22
    1: (1e10, 5.57, 0.5, 35.19),
    2: (525.4, 5.55, 2.09, 39.41),
    3: (112.95, 5.18, 8.17, 59.67),
}


def rows(d8, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-37.956, 1.52, 1.64769),  # 1
        (-83.532, 1.0, None),
        (-534.319, 4.08, 1.7725),
        (-51.466, 0.1, None),
        (42.553, 5.08, 1.72916),  # 5
        (-171439725.185, 0.1, None),
        (25.634, 2.8, 1.52249),
        (31.696, d8, None),
        (-296.224, 1.3, 1.59551),
        (20.553, 3.13, None),  # 10
        (0.0, 3.08, None),
        (-21.557, 1.35, 1.58144),
        (102.583, 1.21, None),
        (-308.613, 4.5, 1.497),
        (-30.433, 0.3, None),  # 15
        (53.387, 4.51, 1.7725),
        (-61.253, d17, None),
        (116624.465, 1.38, 1.51742),
        (36.25, 1.94, None),
        (83.298, 1.2, 1.76182),  # 20
        (38.827, 4.19, 1.741),
        (-61.075, d22, None),  # 22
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
