"""US4412725A/example-1: zoom lens, 8 elements, 20.6 to 38.6 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d6, d16
    1: (20.6, 2.8, 31.27, 23.2228),
    2: (28, 2.8, 14.16, 27.3675),
    3: (38.6, 2.8, 1.08, 33.3053),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (40.7, 1.53, (1.8061, 40.9)),  # 1
        (23.37, 9.1, None),
        (-54.49, 1.36, (1.618, 63.4)),
        (425, 0.1, None),
        (60.078, 2.43, (1.80518, 25.4)),  # 5
        (126.23, d6, None),
        (75.21, 2.98, (1.7725, 49.6)),
        (-122, 0.1, None),
        (19.175, 4.26, (1.72916, 54.7)),
        (50.501, 0.1, None),  # 10
        (22.534, 2.53, (1.618, 63.4)),
        (37.05, 2.53, None),
        (-100.246, 2.56, (1.80518, 25.4)),
        (15.6, 4.19, None),
        (68, 2.54, (1.8061, 40.9)),  # 15
        (-29.3, d16, None),  # 16: stop
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
