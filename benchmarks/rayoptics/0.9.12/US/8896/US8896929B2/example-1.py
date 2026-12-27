"""US8896929B2/example-1: zoom lens, 14 elements, 1 to 1.7 mm, f/2.21 to 2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d14, d16, d23, d27
    1: (1.0, 2.21, 1.0148, 0.2295, 0.5801, 0.0719, 0.021, 0.000414),
    2: (1.304, 2.49, 0.5881, 0.2577, 0.5312, 0.1674, 0.3729, 0.000453),
    3: (1.7, 2.83, 0.2808, 0.3475, 0.328, 0.2569, 0.7041, 0.000512),
}


def rows(d6, d11, d14, d16, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.6369, 0.2297, (1.78472, 25.68)),  # 1: stop
        (9.3362, 0.0741, None),
        (2.491, 0.0532, (1.71299, 53.87)),
        (0.9064, 0.2772, None),
        (-2.6007, 0.0473, (1.72342, 37.95)),  # 5
        (1.9818, d6, None),
        (4.7323, 0.0711, (1.76182, 26.52)),
        (0.7858, 0.2968, (1.72916, 54.68)),
        (-2.5244, 0.0047, None),
        (1.0803, 0.1185, (1.834, 37.16)),  # 10
        (3.9981, d11, None),
        (7.6369, 0.1677, (1.7552, 27.51)),
        (-0.6036, 0.0331, (1.7495, 35.33)),
        (1.0257, d14, None),
        (1.1516, 0.09, (1.58913, 61.14)),  # 15
        (-2.3091, d16, None),
        (-2.2055, 0.0284, (1.51633, 64.14)),
        (0.879, 0.1674, None),
        (-0.4928, 0.0333, (1.62004, 36.26)),
        (1.7523, 0.2153, (1.497, 81.54)),  # 20
        (-0.6534, 0.0051, None),
        (3.0336, 0.1316, (1.6779, 55.34)),
        (-1.8523, d23, None),
        (1.9033, 0.1266, (1.71299, 53.87)),
        (-4.837, 0.4739, None),  # 25
        (0.0, 0.7102, (1.5168, 64.2)),
        (0.0, d27, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
print(json.dumps(out))
