"""US7532410B2/embodiment-3: zoom lens, 11 elements, 14.7 to 17.64 mm, f/1.6 to 1.8. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d10, d12, d19, d23
    1: (14.7, 1.6, 8.32, 23.62, 1.0, 0.94, -0.111682),
    2: (17.64, 1.8, 0.99, 24.07, 4.63, 4.18, -0.154811),
}


def rows(d8, d10, d12, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.427, 4.09, (1.83114, 44.9)),  # 1: stop
        (495.016, 1.0, None),
        (39.306, 1.5, (1.72502, 55.2)),
        (15.36, 6.43, None),
        (-45.783, 1.5, (1.8451, 37.2)),  # 5
        (32.803, 9.65, None),
        (-71.472, 2.9, (1.69367, 30.5)),
        (-29.917, d8, None),
        (58.691, 2.7, (1.84508, 30.5)),
        (-161.939, d10, None),  # 10
        (140.944, 3.61, (1.55788, 62.8)),
        (-29.748, d12, None),
        (26.535, 1.2, (1.84526, 22.7)),
        (18.771, 4.34, None),
        (-14.378, 1.2, (1.83623, 23.2)),  # 15
        (40.864, 5.48, (1.62823, 60.1)),
        (-24.271, 0.2, None),
        (251.937, 6.09, (1.54097, 63.4)),
        (-23.896, d19, None),
        (39.378, 4.16, (1.84513, 22.7)),  # 20
        (-764.975, 11.0, None),
        (0.0, 24.2, (1.5168, 64.2)),
        (0.0, d23, None),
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
