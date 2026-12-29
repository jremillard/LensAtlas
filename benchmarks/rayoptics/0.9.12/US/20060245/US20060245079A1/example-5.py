"""US20060245079A1/example-5: zoom lens, 13 elements, 56.6 to 194 mm, f/4.12 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d23
    1: (56.6, 4.12, 3.6, 18, 41.04),
    2: (134.9, 5.06, 33, 7.1, 49.6),
    3: (194, 5.77, 38.3, 1.5, 58.88),
}


def rows(d5, d10, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (141, 1.8, (1.834, 37.2)),  # 1
        (53.01, 6.5, (1.4978, 82.6)),
        (-86.08, 0.1, None),
        (42.91, 2.7, (1.5168, 64.1)),
        (75.73, d5, None),  # 5
        (-162.22, 3.0, (1.8467, 23.8)),
        (-25.3, 1.0, (1.6516, 58.5)),
        (42.35, 3.0, None),
        (-26.08, 1.0, (1.7725, 49.6)),
        (946.2, d10, None),  # 10
        (0.0, 1.5, None),  # 11: stop
        (111.82, 3.0, (1.4978, 82.6)),
        (-53.55, 0.1, None),
        (38.45, 5.7, (1.603, 65.5)),
        (-25.72, 1.3, (1.8038, 33.9)),  # 15
        (82.45, 0.1, None),
        (25.08, 4.0, (1.618, 63.4)),
        (438.55, 16.5, None),
        (27.83, 1.0, (1.8348, 42.7)),
        (12.93, 4.5, (1.62, 36.2)),  # 20
        (-42.56, 2.5, None),
        (-18.17, 1.0, (1.788, 47.4)),
        (394.32, d23, None),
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
