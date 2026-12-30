"""Compact zoom lens for 35 mm film, f = 38.8 to 61.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d7
    1: (26.462, 17.149),
    2: (16.958, 16.107),
    3: (10.48, 15.429),
}


def rows(d2, d7):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-66.552, 2.0, 1.48914),  # 1
        (59.653, d2, None),
        (15.733, 5.0, 1.51978),
        (-12.148, 1.0, 1.70444),
        (-35.063, 1.809, None),  # 5
        (0.0, 2.614, None),
        (0.0, d7, None),
        (-9.251, 1.9, 1.48914),
        (-16.393, 18.83314, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[3])
lens = build(table)
out["image_3"] = focus(lens)
print(json.dumps(out))
