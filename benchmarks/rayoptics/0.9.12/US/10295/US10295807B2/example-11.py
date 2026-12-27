"""US10295807B2/example-11: zoom lens, 14 elements, 12.755 to 735.335 mm, f/3.89 to 7.51. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d7, d13, d18
    1: (12.755, 3.89, 3.353, 197.32, 2.69),
    2: (80.549, 4.65, 90.765, 90.588, 22.011),
    3: (735.335, 7.51, 124.753, 4.009, 74.601),
}


def rows(d7, d13, d18):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (152.99867, 5.045, (1.603, 65.44)),  # 1
        (118.52506, 16.094, (1.43875, 94.94)),
        (-279.64991, 3.911, None),
        (121.55702, 11.839, (1.43875, 94.94)),
        (0.0, 2.302, None),  # 5
        (-533.75176, 4.0, (1.72047, 34.71)),
        (490.51125, d7, None),
        (183.01113, 1.0, (2.001, 29.13)),
        (33.88346, 2.478, (1.92286, 20.88)),
        (44.86951, 5.186, None),  # 10
        (-36.83072, 3.456, (1.95906, 17.47)),
        (-22.62341, 1.02, (1.7725, 49.6)),
        (308.41883, d13, None),
        (83.16488, 2.786, (1.618, 63.33)),
        (-109.6059, 0.1, None),  # 15
        (53.66158, 3.621, (1.90366, 31.31)),
        (26.29923, 4.297, (1.618, 63.33)),
        (621.66934, d18, None),
        (0.0, 3.378, None),  # 19: stop
        (-53.25428, 1.779, (1.5168, 64.2)),  # 20
        (-347.2237, 31.685, None),
        (317.29896, 2.463, (1.5168, 64.2)),
        (-40.3745, 0.758, None),
        (14.97223, 1.467, (1.83481, 42.72)),
        (12.759, 20.0, None),  # 25
        (0.0, 1.5, (1.5168, 64.2)),
        (0.0, 18.794, None),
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
