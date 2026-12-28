"""US10042152B2/example-2: microscope objective, 17 elements, 1.8 mm, NA 1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d1, d2, d13, d16
    1: (4.86, 0.13, 0.2407, 0.341, 0.9678),
    2: (4.86, 0.17, 0.217, 0.811, 0.4978),
    3: (4.86, 0.19, 0.2056, 1.061, 0.2478),
}


def rows(d1, d2, d13, d16):
    """Radius (0 is flat), thickness, index."""
    return [
        (5.9005, 2.985, 1.738),  # 1
        (-146.0111, 1.3103, 1.61336),
        (5.2486, 2.8414, None),
        (-8.2481, 0.6391, 1.6134),
        (3.9518, 1.5639, None),  # 5
        (-2.5854, 1.4271, 1.63775),
        (9.2067, 2.4908, 1.497),
        (-6.4042, 0.6936, None),
        (61.9312, 0.8, 1.51633),
        (8.4216, 5.1463, 1.43875),  # 10
        (-5.7485, 1.0, 1.63775),
        (-9.5298, d16, None),
        (25.8615, 5.4946, 1.43875),
        (-7.4207, 1.0, 1.63775),
        (-19.2142, d13, None),  # 15
        (10.4332, 4.4572, 1.43875),
        (-175.8765, 1.1, 1.63775),
        (7.4591, 6.1582, 1.43875),
        (-29.5466, 0.15, None),
        (10.7389, 2.6771, 1.59522),  # 20
        (146.1257, 0.15, None),
        (5.0869, 1.7838, 1.741),
        (5.5538, 0.15, None),
        (3.2933, 2.9351, 1.883),
        (3.32, 0.7101, 1.45852),  # 25
        (0.0, d2, 1.40409),
        (0.0, d1, 1.521),
        (0.0, 0.0, None),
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
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = float(build(rows(*spaces), epd).fl_obj)
print(json.dumps(out))
