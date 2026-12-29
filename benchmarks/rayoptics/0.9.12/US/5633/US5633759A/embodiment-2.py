"""US5633759A/embodiment-2: zoom lens, 14 elements, 102.5 to 390.1 mm, f/4.6 to 6.62. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, d5, d9, s9, d20, d25
    1: (102.5, 4.6, 3.863, 56.87, 54.57, 25.573, 37.7499),
    2: (200, 6.3, 42.578, 28.353, 26.053, 15.355, 65.1204),
    3: (390.1, 6.62, 80.664, 4.6, 2.3, 0.999, 102.7467),
}


def rows(d5, d9, s9, d20, d25):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (157.213, 3.3, (1.7495, 35.04)),  # 1
        (88.7, 9.09, (1.4931, 83.58)),
        (-302.925, 0.2, None),
        (87.864, 4.989, (1.4931, 83.58)),
        (235.117, d5, None),  # 5
        (-104.353, 1.8, (1.713, 53.93)),
        (71.982, 5.202, None),
        (104.848, 3.092, (1.7552, 27.51)),
        (-486.232, s9, None),
        (0.0, d9 - s9, None),  # 10: stop
        (-93.851, 1.7, (1.713, 53.93)),
        (60.019, 1.982, None),
        (63.072, 2.988, (1.61293, 36.96)),
        (113.513, 2.683, None),
        (250.35, 3.188, (1.48749, 70.44)),  # 15
        (-58.125, 0.2, None),
        (69.535, 1.7, (1.84666, 23.82)),
        (36.86, 4.791, (1.5168, 64.2)),
        (-96.135, 0.2, None),
        (44.043, 3.692, (1.48749, 70.44)),  # 20
        (-150.605, d20, None),
        (142.369, 1.7, (1.7545, 51.57)),
        (32.415, 4.278, None),
        (-154.466, 4.486, (1.67339, 29.25)),
        (-21.3, 1.8, (1.713, 53.93)),  # 25
        (283.83, d25, None),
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
