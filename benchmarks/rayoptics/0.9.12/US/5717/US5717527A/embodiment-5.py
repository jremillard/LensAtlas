"""US5717527A/embodiment-5: zoom lens, 18 elements, 72.1 to 174.6 mm, f/4.47 to 5.8. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d17, d22, d33
    1: (72.1, 4.47, 2.14865, 40.42375, 52.28636),
    2: (105, 4.99, 9.07345, 24.71704, 61.06827),
    3: (174.6, 5.8, 16.483, 2.65201, 75.72373),
}


def rows(d17, d22, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (98.6601, 2.5, (1.7847, 26.05)),  # 1
        (46.1863, 3.7, None),
        (85.2724, 8.2, (1.80458, 25.5)),
        (-109.4798, 0.1, None),
        (301.6851, 1.8, (1.64, 60.03)),  # 5
        (47, 9.9, None),
        (-44.4511, 1.8, (1.80384, 33.89)),
        (-148.8178, 0.1, None),
        (82.7586, 3.9, (1.74, 28.19)),
        (185.5582, 2.62544, None),  # 10
        (80.1395, 4.5, (1.77279, 49.45)),
        (-230.869, 0.1, None),
        (131.2066, 1.8, (1.74, 28.19)),
        (34.7685, 6.9, (1.49782, 82.52)),
        (-227.2212, 0.1, None),  # 15
        (57.9478, 3.5, (1.64, 60.03)),
        (198.8407, d17, None),
        (-634.3708, 1.6, (1.77279, 49.45)),
        (24.1129, 4.2, (1.7847, 26.05)),
        (77.0897, 2.1, None),  # 20
        (-88.6913, 1.6, (1.6968, 55.6)),
        (88.6913, d22, None),
        (0.0, 1.0, None),  # 23: stop
        (208.1505, 3.4, (1.64, 60.03)),
        (-75.7259, 0.1, None),  # 25
        (28.8092, 6.8, (1.48749, 70.41)),
        (-38.4094, 1.4, (1.80384, 33.89)),
        (38.4094, 4.8, (1.48749, 70.41)),
        (893.946, 13.4, None),
        (251.6073, 4.3, (1.74077, 27.63)),  # 30
        (-44.6108, 16.7, None),
        (-24.1183, 1.4, (1.79668, 45.37)),
        (-90.5006, d33, None),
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
