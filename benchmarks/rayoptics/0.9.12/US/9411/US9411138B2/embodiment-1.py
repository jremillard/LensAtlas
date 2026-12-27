"""US9411138B2/embodiment-1: zoom lens, 22 elements, 51.497 to 145.41 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d7, d13, d15, d20
    1: (51.497, 2.89, 2.256913, 6.345383, 18.108398, 23.644306),
    2: (75.598, 2.89, 17.177705, 7.014698, 14.265386, 11.897212),
    3: (145.41, 2.89, 32.098497, 12.305472, 3.603668, 2.347364),
}


def rows(d7, d13, d15, d20):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.733, 1.78, (1.71736, 29.5)),  # 1
        (52.989, 7.59, (1.497, 81.61)),
        (222.246, 0.1, None),
        (73.725, 6.0, (1.497, 81.61)),
        (333.378, 0.1, None),  # 5
        (75.334, 6.23, (1.497, 81.61)),
        (9864.61, d7, None),
        (-531.978, 4.67, (1.90366, 31.31)),
        (-43.272, 1.5, (1.7433, 49.22)),
        (49.089, 3.001, None),  # 10
        (-112.269, 0.82, (1.7725, 49.62)),
        (26.284, 4.76, (1.84666, 23.78)),
        (313.408, d13, None),
        (-40.499, 1.0, (1.7725, 49.62)),
        (136.53, d15, None),  # 15
        (-932.828, 3.21, (1.7725, 49.62)),
        (-68.569, 0.1, None),
        (83.254, 7.24, (1.63854, 55.45)),
        (-35.194, 1.0, (1.84666, 23.78)),
        (-133.659, d20, None),  # 20
        (0.0, 0.65, None),  # 21: stop
        (40.626, 4.56, (1.497, 81.61)),
        (-155.23, 0.1, None),
        (35.283, 2.59, (1.7725, 49.62)),
        (42.485, 10.505, None),  # 25
        (96.288, 3.93, (1.80518, 25.46)),
        (-38.516, 0.8, (1.6398, 34.57)),
        (66.551, 3.0, None),
        (-79.947, 0.8, (1.70154, 41.15)),
        (30.4, 2.249, None),  # 30
        (55.309, 2.92, (1.54814, 45.82)),
        (-110.948, 0.1, None),
        (83.313, 4.27, (1.497, 81.61)),
        (-21.47, 1.0, (1.84666, 23.78)),
        (-470.282, 7.799, None),  # 35
        (56.262, 4.08, (1.84666, 23.78)),
        (-57.712, 0.57, None),
        (-44.037, 1.28, (1.7725, 49.62)),
        (500.0, 25.341, None),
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
