"""US6962447B2/embodiment-1: eyepiece, 3 elements, 47.62 to 60.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d8
    1: (47.62, None, 1, 4.073, 27.5606),
    2: (50, None, 1.655, 3.417, 29.8109),
    3: (60.75, None, 4.073, 1, 39.9094),
}


def rows(d4, d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 82.4, (1.51633, 64.14)),  # 1: stop
        (0.0, 9.0, None),
        (69.592, 4.95, (1.62041, 60.29)),
        (-48.494, d4, None),
        (21.408, 5.07, (1.7725, 49.6)),  # 5
        (51.041, d6, None),
        (-436.87, 1.5, (1.80518, 25.42)),
        (21.601, d8, None),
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
print(json.dumps(out))
