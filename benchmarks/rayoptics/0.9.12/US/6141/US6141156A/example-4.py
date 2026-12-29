"""US6141156A/example-4: zoom lens, 17 elements, 81.976 to 390 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19

POSITIONS = {  # focal length, F-number, d5, d13, d18, s18, d20, d25, d28
    1: (81.976, 4.6, 3.28216, 29.41049, 4.99631, 2.99631, 36.32903, 27.49313, 40.9778),
    2: (200, None, 42.32542, 16.32822, 18.07858, 16.07858, 25.55992, 18.06029, 61.17974),
    3: (390, 5.701, 60.55287, 3.11555, 31.29125, 29.29125, 29.88582, 3.54032, 71.37383),
}


def rows(d5, d13, d18, s18, d20, d25, d28):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (126.4683, 3.7, (1.805182, 25.41)),  # 1
        (79.8195, 11.0, (1.49782, 82.52)),
        (-919.6837, 0.2, None),
        (126.4244, 7.1, (1.48749, 70.41)),
        (-801.5821, d5, None),  # 5
        (-654.6276, 3.8, (1.805182, 25.41)),
        (-57.1588, 1.8, (1.79631, 40.9)),
        (191.624, 3.9836, None),
        (-89.7904, 1.7, (1.64, 60.03)),
        (33.2136, 3.5, (1.80384, 33.89)),  # 10
        (78.622, 5.2156, None),
        (-118.7153, 2.0, (1.796681, 45.37)),
        (2148.6437, d13, None),
        (68.2852, 4.2, (1.48749, 70.41)),
        (-176.2925, 0.2, None),  # 15
        (61.4056, 5.2, (1.49782, 82.52)),
        (-90.2467, 2.0, (1.772789, 49.45)),
        (-561.3466, s18, None),
        (0.0, d18 - s18, None),  # 19: stop
        (-62.6838, 2.5, (1.48749, 70.41)),  # 20
        (-144.0193, d20, None),
        (147.6454, 5.1, (1.48749, 70.41)),
        (-30.7496, 1.5, (1.805182, 25.35)),
        (-53.5466, 0.2, None),
        (49.6104, 2.9, (1.48749, 70.41)),  # 25
        (418.8685, d25, None),
        (-66.6285, 1.4, (1.796681, 45.37)),
        (25.4283, 4.0, (1.805182, 25.35)),
        (99.8403, d28, None),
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
