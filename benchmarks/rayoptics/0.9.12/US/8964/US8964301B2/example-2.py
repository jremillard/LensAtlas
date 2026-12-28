"""US8964301B2/example-2: zoom lens, 15 elements, 1 to 1.29 mm, f/2 to 2.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 124.553
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d12, d16, d18, d27, d31
    1: (1.0, 2.0, 0.794, 3.124, 0.204, 0.026, 0.001069),
    2: (1.19, 2.43, 0.311, 2.566, 1.027, 0.244, 0.001119),
    3: (1.29, 2.63, 0.134, 2.253, 1.425, 0.336, 0.001373),
}


def rows(d12, d16, d18, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (4.11, 0.568, (1.7725, 49.6)),  # 1: stop
        (11.255, 0.01, None),
        (3.081, 0.114, (1.7725, 49.6)),
        (1.579, 0.545, None),
        (5.425, 0.109, (1.7725, 49.6)),  # 5
        (2.008, 0.494, None),
        (-4.671, 0.088, (1.8467, 23.78)),
        (3.97, 0.832, None),
        (-2.204, 0.099, (1.618, 63.33)),
        (11.273, 0.01, None),  # 10
        (10.929, 0.586, (1.5182, 58.9)),
        (-2.123, d12, None),
        (-87.319, 0.248, (1.834, 37.16)),
        (-5.951, 0.038, None),
        (4.07, 0.274, (1.788, 47.37)),  # 15
        (28.959, d16, None),
        (6.234, 0.149, (1.4875, 70.23)),
        (-7.312, d18, None),
        (2.266, 0.152, (1.5955, 39.24)),
        (1.495, 0.15, None),  # 20
        (18.187, 0.174, (1.5163, 64.14)),
        (-3.469, 0.121, None),
        (-1.319, 0.07, (1.8061, 33.27)),
        (3.119, 0.406, (1.497, 81.54)),
        (-1.92, 0.115, None),  # 25
        (7.715, 0.505, (1.4875, 70.23)),
        (-1.85, d27, None),
        (4.552, 0.374, (1.5163, 64.14)),
        (-4.927, 0.987, None),
        (0.0, 1.558, (1.5168, 64.2)),  # 30
        (0.0, d31, None),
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
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(build(table, focal / f_number)).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))
