"""US7605985B2/example-1: projection lens, 16 elements, 1 to 1.46 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d14, d18, d20, s20, d30, d34
    1: (1, 2.8, 1.0995, 0.7216, 2.4685, 1.062, 0.145, 0.062, -0.0001),
    2: (1.255, 2.8, 0.8286, 0.4373, 1.8915, 1.7616, 1.1497, 0.4944, -0.0001),
    3: (1.46, 2.8, 0.6929, 0.5656, 1.0971, 2.1479, 1.8602, 0.9099, 0),
}


def rows(d8, d14, d18, d20, s20, d30, d34):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (3.969, 0.3403, (1.7725, 49.6)),  # 1
        (23.0869, 0.0084, None),
        (4.2759, 0.1088, (1.497, 81.6)),
        (1.597, 0.4594, None),
        (49.572, 0.1004, (1.497, 81.6)),  # 5
        (2.0115, 0.3775, None),
        (-5.0098, 0.0962, (1.80518, 25.4)),
        (3.0802, d8, None),
        (-6.185, 0.2501, (1.80518, 25.4)),
        (-2.8429, 0.0084, None),  # 10
        (2.9169, 0.1349, (1.8061, 40.9)),
        (5.0736, 0.0209, None),
        (2.5806, 0.0837, (1.51633, 64.1)),
        (1.8348, d14, None),
        (-23.0837, 0.0732, (1.497, 81.6)),  # 15
        (4.4488, 0.021, None),
        (2.8273, 0.1838, (1.56384, 60.7)),
        (0.0, d18, None),
        (4.5106, 0.2459, (1.497, 81.6)),
        (-4.5106, s20, None),  # 20
        (0.0, d20 - s20, None),  # 21: stop
        (1.6316, 0.0586, (1.51633, 64.1)),
        (1.2957, 0.3607, None),
        (-1.0008, 0.069, (1.83481, 42.7)),
        (-50.9456, 0.0383, None),  # 25
        (0.0, 0.21, (1.497, 81.6)),
        (-1.5358, 0.0071, None),
        (-6.9341, 0.2544, (1.497, 81.6)),
        (-1.4451, 0.0071, None),
        (-12.4824, 0.1862, (1.497, 81.6)),  # 30
        (-2.1616, d30, None),
        (2.799, 0.2099, (1.497, 81.6)),
        (-14.6746, 0.5841, None),
        (0.0, 2.82, (1.68893, 31.1)),
        (0.0, d34, None),  # 35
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
