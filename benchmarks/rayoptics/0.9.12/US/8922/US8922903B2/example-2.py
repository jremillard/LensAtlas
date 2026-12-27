"""US8922903B2/example-2: zoom lens, 15 elements, 1 to 1.7 mm, f/1.7 to 1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d15, d19, d25, d29
    1: (1.0, 1.7, 0.6912, 0.0109, 0.6065, 0.0133, 0.0108, 0.000228),
    2: (1.304, 1.85, 0.4063, 0.1412, 0.5087, 0.1087, 0.1678, 0.000243),
    3: (1.7, 1.99, 0.1559, 0.4088, 0.4235, 0.2694, 0.0751, 0.000239),
}


def rows(d6, d11, d15, d19, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (6.1141, 0.1106, (1.8, 29.84)),  # 1: stop
        (-5.9605, 0.1609, None),
        (6.9922, 0.0408, (1.497, 81.61)),
        (0.9641, 0.2022, None),
        (-1.4778, 0.0387, (1.62004, 36.26)),  # 5
        (3.1251, d6, None),
        (2.4381, 0.1585, (1.7725, 49.6)),
        (-2.2262, 0.0043, None),
        (1.1233, 0.2257, (1.618, 63.33)),
        (-1.9287, 0.0397, (1.7847, 26.29)),  # 10
        (7.0828, d11, None),
        (0.9626, 0.1293, (1.51633, 64.14)),
        (0.5559, 0.1783, None),
        (-0.9978, 0.0301, (1.58267, 46.42)),
        (-5.9737, d15, None),  # 15
        (8.7854, 0.0844, (1.80809, 22.76)),
        (-2.358, 0.0825, None),
        (0.9649, 0.1531, (1.497, 81.61)),
        (-10.9529, d19, None),
        (1.9557, 0.1031, (1.6779, 55.34)),  # 20
        (-2.3178, 0.0258, (1.51742, 52.43)),
        (0.5626, 0.2732, None),
        (-0.7028, 0.064, (1.74077, 27.79)),
        (1.1915, 0.1888, (1.618, 63.33)),
        (-0.7981, d25, None),  # 25
        (1.1023, 0.1236, (1.7725, 49.6)),
        (-8.8006, 0.3568, None),
        (0.0, 0.623, (1.51633, 64.14)),
        (0.0, d29, None),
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
print(json.dumps(out))
