"""US8896929B2/table-10: zoom lens, 15 elements, 1 to 1.7 mm, f/2.2 to 2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d14, d16, d18, d25, d29
    1: (1.0, 2.2, 0.5397, 0.0742, 0.0438, 0.1426, 0.0221, 0.000163),
    2: (1.304, 2.53, 0.2688, 0.0902, 0.1092, 0.2056, 0.1486, 0.000172),
    3: (1.7, 2.86, 0.0234, 0.1961, 0.2644, 0.2367, 0.1017, 0.000336),
}


def rows(d9, d14, d16, d18, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.9343, 0.0929, (1.72342, 37.95)),  # 1: stop
        (0.0, 0.3878, None),
        (10.0481, 0.0357, (1.51633, 64.14)),
        (0.6784, 0.0732, None),
        (-2.9313, 0.0532, (1.63854, 55.38)),  # 5
        (-1.3293, 0.0794, None),
        (-0.8714, 0.0359, (1.65412, 39.68)),
        (0.9599, 0.0715, (1.72825, 28.46)),
        (0.0, d9, None),
        (1.5323, 0.0288, (1.74, 28.3)),  # 10
        (0.6099, 0.1082, (1.497, 81.54)),
        (-4.1877, 0.0028, None),
        (0.8022, 0.1036, (1.6968, 55.53)),
        (-3.1732, d14, None),
        (0.7869, 0.0572, (1.53172, 48.84)),  # 15
        (0.4302, d16, None),
        (0.4209, 0.1141, (1.62041, 60.29)),
        (0.4944, d18, None),
        (-0.5303, 0.0243, (1.65844, 50.88)),
        (0.6895, 0.0698, None),  # 20
        (0.979, 0.1066, (1.717, 47.92)),
        (-0.532, 0.1984, None),
        (-0.4168, 0.0273, (1.53172, 48.84)),
        (0.4867, 0.2098, (1.497, 81.54)),
        (-0.7239, d25, None),  # 25
        (1.2051, 0.0821, (1.7725, 49.6)),
        (-3.7984, 0.2966, None),
        (0.0, 0.4286, (1.51633, 64.14)),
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
