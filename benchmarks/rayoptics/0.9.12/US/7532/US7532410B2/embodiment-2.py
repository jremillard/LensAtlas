"""US7532410B2/embodiment-2: zoom lens, 12 elements, 14.67 to 17.61 mm, f/1.6 to 1.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d10, d14, d21, d25
    1: (14.67, 1.6, 8.13, 22.71, 0.98, 0.97, -0.106107),
    2: (17.61, 1.83, 2.67, 20.83, 7.62, 1.68, -0.160168),
}


def rows(d8, d10, d14, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (62.205, 4.37, (1.713, 53.9)),  # 1: stop
        (-536.909, 0.2, None),
        (40.484, 1.5, (1.713, 53.9)),
        (15.541, 6.93, None),
        (-33.76, 1.5, (1.8061, 33.3)),  # 5
        (33.76, 7.32, None),
        (-47.203, 2.9, (1.6727, 32.2)),
        (-25.874, d8, None),
        (54.586, 3.5, (1.8061, 33.3)),
        (-82.783, d10, None),  # 10
        (186.153, 1.1, (1.84666, 23.8)),
        (45.957, 0.9, None),
        (44.322, 4.1, (1.60311, 60.6)),
        (-33.392, d14, None),
        (23.364, 1.2, (1.51742, 52.2)),  # 15
        (15.553, 4.89, None),
        (-14.025, 1.2, (1.8061, 33.3)),
        (38.557, 5.95, (1.6516, 58.5)),
        (-22.481, 0.2, None),
        (150.568, 4.57, (1.60311, 60.6)),  # 20
        (-31.843, d21, None),
        (53.254, 4.86, (1.60311, 60.6)),
        (-53.254, 11.0, None),
        (0.0, 24.2, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
