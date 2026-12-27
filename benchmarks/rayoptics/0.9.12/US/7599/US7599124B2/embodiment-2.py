"""US7599124B2/embodiment-2: zoom lens, 19 elements, 71.5 to 194 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d3, d8, d16, d21
    1: (71.5, 2.88, 18.88, 1.588, 30.121, 13.421),
    2: (116.9, 2.88, 18.99, 22.737, 20.577, 1.816),
    3: (194.0, 2.88, 18.99, 36.836, 2.672, 5.622),
}


def rows(d3, d8, d16, d21):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (153.7735, 2.0, (1.7725, 49.6)),  # 1
        (74.6839, 10.0, (1.48749, 70.2)),
        (-4608.9863, d3, None),
        (147.3139, 2.0, (1.80518, 25.4)),
        (99.4765, 8.0, (1.497, 81.6)),  # 5
        (845.5814, 0.2, None),
        (86.2302, 8.0, (1.497, 81.6)),
        (-537.2767, d8, None),
        (-750.6938, 4.0, (1.80518, 25.4)),
        (-71.8458, 1.5, (1.7725, 49.6)),  # 10
        (45.2761, 5.0, None),
        (-112.0637, 1.2, (1.48749, 70.2)),
        (47.1833, 4.0, (1.80518, 25.4)),
        (216.6493, 3.8, None),
        (-62.1003, 1.2, (1.7725, 49.6)),  # 15
        (-600.9493, d16, None),
        (-221.4068, 4.0, (1.6968, 55.5)),
        (-86.3703, 0.2, None),
        (213.1997, 7.0, (1.51633, 64.2)),
        (-47.6529, 1.2, (1.71736, 29.5)),  # 20
        (-120.4839, d21, None),
        (65.3145, 4.5, (1.48749, 70.2)),
        (462.6483, 0.2, None),
        (34.3915, 6.0, (1.497, 81.6)),
        (136.2786, 3.0, None),  # 25
        (0.0, 6.0, None),  # 26: stop
        (-528.3799, 2.0, (1.64769, 33.8)),
        (53.4868, 20.0, None),
        (112.8329, 4.0, (1.51633, 64.2)),
        (-82.7673, 20.0, None),  # 30
        (-24.5534, 1.5, (1.7725, 49.6)),
        (-67.5273, 0.2, None),
        (60.5735, 5.0, (1.62004, 36.3)),
        (-387.9204, 40.756, None),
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
