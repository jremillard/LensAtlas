"""US8228605B2/embodiment-2: zoom lens, 17 elements, 71.75 to 292 mm, f/4.1 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d12, d18, d30
    1: (71.75, 4.1, 3.5, 31.2341, 4.3009, 47.536995),
    2: (150.0, 4.83, 32.0254, 17.5696, 2.0, 62.698804),
    3: (292.0, 5.85, 46.4397, 2.5, 6.0952, 81.583349),
}


def rows(d5, d12, d18, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (343.8744, 3.8144, (1.48749, 70.2)),  # 1
        (-343.8744, 14.8434, None),
        (65.4212, 1.5, (1.69895, 30.1)),
        (46.5711, 8.4101, (1.43875, 94.9)),
        (-648.0663, d5, None),  # 5
        (-213.5045, 1.2, (1.7725, 49.6)),
        (56.253, 3.0571, None),
        (-55.1425, 1.2, (1.7725, 49.6)),
        (47.9635, 4.1563, (1.84666, 23.8)),
        (-133.8489, 1.3243, None),  # 10
        (-49.3822, 1.2, (1.618, 63.4)),
        (-169.9332, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (79.138, 4.3069, (1.883, 40.8)),
        (-79.138, 0.2, None),  # 15
        (56.1087, 5.8909, (1.497, 81.5)),
        (-45.5752, 1.2, (1.90366, 31.3)),
        (156.9544, d18, None),
        (49.6914, 5.071, (1.48749, 70.2)),
        (-64.2211, 1.0, (1.91082, 35.3)),  # 20
        (64.2211, 0.2, None),
        (34.7404, 5.9458, (1.51742, 52.2)),
        (-82.3989, 14.1294, None),
        (1471.7974, 3.0, (1.8061, 33.3)),
        (-27.2433, 1.0, (1.7725, 49.6)),  # 25
        (42.4849, 3.5054, None),
        (65.984, 3.1265, (1.8061, 40.7)),
        (-134.3988, 9.0657, None),
        (-20.1696, 1.2, (1.7725, 49.6)),
        (-33.3862, d30, None),  # 30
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
