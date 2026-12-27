"""US11484187B2/example-6: zoom lens, 9 elements, 0.95 to 1.03 mm, f/5.51 to 5.75. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d9, d14, d23
    1: (0.95, 5.51, 0.26, 0.62, -0.057896),
    2: (1.03, 5.75, 0.565, 0.315, -0.304527),
}


def rows(d9, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.3, 1.77066),  # 1
        (0.703, 0.43, None),
        (0.0, 0.3, 1.523),
        (0.0, 0.152, None),
        (-2.439, 0.3, 2.01169),  # 5
        (0.0, 0.45, 1.73234),
        (-1.5821, 0.03, None),
        (3.175, 0.73, 1.82017),
        (-2.4256, d9, None),
        (-4.6121, 0.31, 2.01169),  # 10
        (0.0, 0.0, None),
        (0.0, 0.02, None),  # 12: stop
        (2.4154, 0.72, 1.9343),
        (1.1456, d14, None),
        (2.7365, 0.48, 1.88815),  # 15
        (-77.2763, 0.08, None),
        (1.6566, 0.94, 1.73234),
        (-1.5656, 0.3, 2.01169),
        (-1469.9702, 0.41, None),
        (0.0, 0.4, 1.51825),  # 20
        (0.0, 0.02, 1.515),
        (0.0, 0.5, 1.6135),
        (0.0, d23, None),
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
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
