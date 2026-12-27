"""US10725272B2/example-8: zoom lens, 14 elements, 72.1 to 292 mm, f/4.71 to 6.49. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d5, d10, d12, d23, d25
    1: (72.1, 4.71, 2.5, 32.517, 10.875, 6.586, 43.072114),
    2: (100.0, 4.69, 24.944, 27.845, 12.288, 6.43, 42.886943),
    3: (292.0, 6.49, 52.518, 2.15, 16.347, 6.515, 70.022531),
}


def rows(d5, d10, d12, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (94.0, 5.6, (1.5168, 63.88)),  # 1
        (-475.1178, 0.2, None),
        (128.0, 1.7, (1.62004, 36.4)),
        (39.6, 8.0, (1.5168, 63.88)),
        (485.7465, d5, None),  # 5
        (-132.521, 1.3, (1.6968, 55.52)),
        (20.5172, 4.0, (1.84666, 23.8)),
        (68.1, 2.042, None),
        (-63.5, 1.2, (1.85026, 32.35)),
        (115.6235, d10, None),  # 10
        (101.8918, 3.4, (1.58913, 61.22)),
        (-69.9544, d12, None),
        (39.2, 5.5, (1.497, 81.73)),
        (-39.2, 1.3, (1.85026, 32.35)),
        (212.6596, 0.2, None),  # 15
        (51.4164, 3.7, (1.48749, 70.31)),
        (-99.0728, 1.373, None),
        (0.0, 23.152, None),  # 18: stop
        (-80.0, 3.3, (1.801, 34.92)),
        (-17.8244, 1.0, (1.7, 48.11)),  # 20
        (29.4302, 2.0, None),
        (34.1234, 3.8, (1.60342, 38.03)),
        (-54.6969, d23, None),
        (-20.3466, 1.0, (1.7725, 49.62)),
        (-34.1069, d25, None),  # 25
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
