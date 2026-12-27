"""US11484187B2/example-3: zoom lens, 8 elements, 0.98 to 1.06 mm, f/5.74 to 5.97. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d13, d22
    1: (0.98, 5.74, 0.26, 0.63, -0.085688),
    2: (1.06, 5.97, 0.54, 0.34, -0.327026),
}


def rows(d8, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.3, 1.77066),  # 1
        (0.703, 0.48, None),
        (0.0, 0.3, 1.523),
        (0.0, 0.11, None),
        (-2.461, 0.52, 1.51825),  # 5
        (-1.485, 0.08, None),
        (2.92, 0.77, 1.75844),
        (-1.961, d8, None),
        (-1.8, 0.402, 1.85504),
        (-1.9191, 0.02, None),  # 10
        (0.0, 0.0, None),  # 11: stop
        (5.0, 0.628, 1.97189),
        (1.1897, d13, None),
        (2.703, 0.48, 1.88815),
        (0.0, 0.08, None),  # 15
        (1.717, 0.93, 1.73234),
        (-1.717, 0.3, 2.01169),
        (0.0, 0.45, None),
        (0.0, 0.4, 1.51825),
        (0.0, 0.02, 1.515),  # 20
        (0.0, 0.5, 1.6135),
        (0.0, d22, None),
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
