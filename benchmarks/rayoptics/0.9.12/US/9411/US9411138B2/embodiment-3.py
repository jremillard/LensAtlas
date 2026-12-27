"""US9411138B2/embodiment-3: zoom lens, 22 elements, 51.503 to 145.403 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d7, d15, d20
    1: (51.503, 2.9, 2.503731, 17.05882, 20.836236),
    2: (76.155, 2.9, 18.441625, 13.549924, 8.407237),
    3: (145.403, 2.9, 34.379519, 3.670568, 2.348699),
}


def rows(d7, d15, d20):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (119.206, 1.78, (1.71736, 29.5)),  # 1
        (58.28, 6.04, (1.497, 81.61)),
        (178.942, 0.1, None),
        (76.083, 6.0, (1.497, 81.61)),
        (888.184, 0.1, None),  # 5
        (76.083, 5.7, (1.497, 81.61)),
        (784.1, d7, None),
        (-345.084, 4.09, (1.90366, 31.31)),
        (-45.819, 1.5, (1.7433, 49.22)),
        (48.413, 2.484, None),  # 10
        (-180.95, 0.82, (1.7725, 49.62)),
        (28.716, 4.15, (1.84666, 23.78)),
        (235.518, 11.951491, None),
        (-37.308, 1.0, (1.7725, 49.62)),
        (221.879, d15, None),  # 15
        (-255.488, 3.0, (1.7725, 49.62)),
        (-64.046, 0.1, None),
        (88.466, 6.07, (1.63854, 55.45)),
        (-34.873, 1.0, (1.84666, 23.78)),
        (-99.602, d20, None),  # 20
        (0.0, 0.65, None),  # 21: stop
        (36.311, 4.71, (1.497, 81.61)),
        (-390.307, 0.1, None),
        (47.574, 3.5, (1.7725, 49.62)),
        (67.601, 9.212, None),  # 25
        (92.107, 4.13, (1.80518, 25.46)),
        (-39.626, 0.8, (1.6398, 34.57)),
        (59.936, 2.924, None),
        (-78.496, 0.8, (1.70154, 41.15)),
        (31.743, 2.526, None),  # 30
        (77.225, 2.98, (1.54814, 45.82)),
        (-77.225, 0.1, None),
        (135.508, 5.8, (1.497, 81.61)),
        (-19.159, 1.0, (1.84666, 23.78)),
        (-226.873, 9.493, None),  # 35
        (53.142, 4.56, (1.84666, 23.78)),
        (-53.142, 0.54, None),
        (-43.007, 1.28, (1.7725, 49.62)),
        (500.0, 25.610723, None),
        (0.0, 2.0, (1.5168, 64.2)),  # 40
        (0.0, 1.0, None),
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
