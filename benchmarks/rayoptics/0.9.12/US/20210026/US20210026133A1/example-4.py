"""US20210026133A1/example-4: zoom lens, 14 elements, 72.1 to 292.1 mm, f/4.71 to 6.49. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d10, d12, d25
    1: (72.1, 4.707, 2.306, 32.727, 10.112, 43.294),
    2: (135, 4.863, 36.768, 21.603, 13.56, 45.652),
    3: (292.1, 6.494, 51.599, 2.157, 16.367, 70.374),
}


def rows(d5, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (93.841, 5.6, (1.5168, 63.88)),  # 1
        (-447.915, 0.2, None),
        (112.303, 1.7, (1.61155, 31.26)),
        (39.024, 8.0, (1.51742, 52.2)),
        (262.5, d5, None),  # 5
        (-239.035, 1.3, (1.6968, 55.52)),
        (20.159, 4.0, (1.80809, 22.74)),
        (61.046, 2.038, None),
        (-54.537, 1.4, (1.85026, 32.35)),
        (167.455, d10, None),  # 10
        (102.636, 3.4, (1.58913, 61.22)),
        (-68.899, d12, None),
        (39.218, 5.5, (1.497, 81.73)),
        (-39.212, 1.3, (1.85026, 32.35)),
        (207.543, 0.2, None),  # 15
        (51.63, 3.7, (1.48749, 70.31)),
        (-98.216, 0.9, None),
        (0.0, 23.297, None),  # 18: stop
        (-79.941, 3.3, (1.801, 34.92)),
        (-17.991, 1.0, (1.7, 48.11)),  # 20
        (29.977, 2.0, None),
        (35.573, 3.5, (1.60342, 38.03)),
        (-52.781, 6.6996, None),
        (-20.538, 1.2, (1.7725, 49.62)),
        (-34.657, d25, None),  # 25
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
