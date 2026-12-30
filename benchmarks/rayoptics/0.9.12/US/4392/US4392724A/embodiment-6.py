"""Telephoto lens, 12 elements, 210 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10, d22
    1: (1e10, 25.716, 13.83, 43.600078),
    2: (479.6208, 33.716, 39.948, 43.603613),
}


def rows(d6, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (56.301, 9.5, 1.6968),  # 1
        (9668.693, 3.1, None),
        (42.374, 11.5, 1.62041),
        (68.455, 2.5, None),
        (3944.716, 5.6, 1.72825),  # 5
        (28.393, d6, None),
        (-41.143, 3.9, 1.59551),
        (-48.91, 4.1, None),
        (165.842, 5.0, 1.7335),
        (-76.597, d10, None),  # 10
        (35.545, 1.0, 1.79668),
        (17.78, 1.8, None),
        (32.293, 4.8, 1.59507),
        (-25.322, 1.0, None),
        (-25.59, 1.0, 1.77279),  # 15
        (40.631, 2.75, 1.59507),
        (136.476, 14.29, None),
        (109.029, 1.5, 1.79631),
        (37.535, 10.0, 1.51823),
        (-23.34, 0.1, None),  # 20
        (-87.1, 1.0, 1.78797),
        (83.34, d22, None),  # 22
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
out["m_2"] = magnification(lens)
print(json.dumps(out))
