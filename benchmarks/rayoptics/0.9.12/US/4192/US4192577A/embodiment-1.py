"""US4192577A/embodiment-1: zoom lens, 12 elements, 131.5 to 51.5 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d11, d13, s13, d22
    1: (131.5, 3.6, 34.69, 3.67, 2.5, 1.75, 44.552),
    2: (51.5, 3.6, 1.09, 30.19, 9.57, 8.82, 44.5739),
}


def rows(d5, d11, d13, s13, d22):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (86.86, 1.7, (1.8052, 25.4)),  # 1
        (46.23, 5.9, (1.67, 57.1)),
        (148.12, 0.1, None),
        (70.02, 4.6, (1.6783, 49)),
        (580, d5, None),  # 5
        (-683.8, 1.3, (1.6968, 55.5)),
        (22.73, 4.6, None),
        (-268.06, 1.2, (1.6583, 58.5)),
        (72.97, 0.5, None),
        (33.01, 3.0, (1.8052, 25.4)),  # 10
        (103, d11, None),
        (-43.55, 1.2, (1.67, 57.1)),
        (-104.04, s13, None),
        (0.0, d13 - s13, None),  # 14: stop
        (90.98, 4.5, (1.6214, 61.3)),  # 15
        (-54.03, 0.1, None),
        (36.97, 6.5, (1.5168, 64)),
        (-45.15, 2.0, (1.8074, 31.6)),
        (375.3, 27.5, None),
        (295.8, 4.0, (1.6214, 61.3)),  # 20
        (-48.74, 7.05, None),
        (-24.41, 2.0, (1.67, 47.2)),
        (-56.36, d22, None),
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
