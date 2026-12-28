"""US8456767B2/example-3: zoom lens, 6 elements, 1.7 to 1.63 mm, f/7.93 to 7.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, object distance, d4, d6
    1: (1.7, 7.93, 18.7, 0.34, 0.92),
    2: (1.63, 7.94, 5.66, 0.78, 0.48),
}


def rows(d4, d6):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.38, 1.88815),  # 1
        (1.217, 0.68, None),
        (-10.344, 0.67, 1.88815),
        (-18.708, d4, None),
        (1.465, 0.49, 1.59143),  # 5
        (1.748, d6, None),
        (0.0, 0.2, None),  # 7: stop
        (4.217, 1.11, 1.77621),
        (-4.217, 0.62, None),
        (0.0, 0.31, 1.51564),  # 10
        (0.0, 0.62, None),
        (4.197, 1.58, 1.48915),
        (-1.902, 0.4, 1.9343),
        (-4.776, 1.22, None),
        (0.0, 0.4, 1.52498),  # 15
        (0.0, 0.3, None),
        (0.0, 0.4, 1.51825),
        (0.0, 1.0, 1.50801),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=distance)
    out[f"f_{position}"] = first_order(lens).efl / 1.50801
print(json.dumps(out))
