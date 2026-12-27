"""US9778445B2/example-1: zoom lens, 24 elements, 13.434 to 486.399 mm, f/2.48 to 7.02. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d8, d17, d23, d26
    1: (13.434, 2.48, 3.757, 84.43, 3.0, 46.277),
    2: (67.129, 4.04, 51.827, 36.36, 20.702, 28.575),
    3: (486.399, 7.02, 85.224, 2.963, 47.624, 1.653),
}


def rows(d8, d17, d23, d26):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.6403, 2.193, (1.54341, 64.11)),  # 1
        (53.1426, 17.928, (1.497, 81.54)),
        (-784.39213, 0.243, None),
        (83.21753, 2.024, (1.83827, 42.96)),
        (51.29111, 12.031, (1.497, 81.54)),  # 5
        (3247.30104, 2.34, None),
        (-360.86227, 2.601, (1.58913, 61.13)),
        (276.94512, d8, None),
        (-245.08935, 1.0, (1.7097, 56.02)),
        (54.43469, 2.615, None),  # 10
        (-108.08718, 1.0, (1.71299, 53.87)),
        (62.57532, 1.056, None),
        (28.43116, 3.389, (1.95001, 17.5)),
        (63.39468, 2.599, (1.79507, 48.49)),
        (27.10153, 3.759, None),  # 15
        (-74.55103, 0.8, (1.74035, 53.96)),
        (96.67023, d17, None),
        (289.49075, 2.818, (1.78003, 50)),
        (-62.24178, 9.153, None),
        (56.50669, 3.831, (1.72888, 55.06)),  # 20
        (-32.96701, 0.823, (1.89959, 23.21)),
        (-104.74184, 3.0, None),
        (0.0, d23, None),  # 23: stop
        (-44.75934, 0.81, (1.885, 39.5)),
        (14.74807, 2.35, (2.00001, 26.03)),  # 25
        (42.94455, d26, None),
        (23.75891, 4.056, (1.497, 81.54)),
        (-85.9001, 0.263, None),
        (40.89615, 1.2, (1.79905, 47.58)),
        (15.85152, 5.348, (1.52737, 75.11)),  # 30
        (-34.02029, 0.166, None),
        (-29.26989, 0.8, (1.8, 48)),
        (27.30973, 3.41, (1.58644, 66.7)),
        (-58.659, 0.1, None),
        (46.43391, 3.77, (1.62474, 58.25)),  # 35
        (-28.14008, 0.8, (1.80001, 48)),
        (-93.70162, 10.0, None),
        (-75.95737, 0.8, (1.79998, 48)),
        (9.89884, 3.996, (1.72738, 28.63)),
        (2785.29076, 5.0, None),  # 40
        (0.0, 4.0, (1.51633, 64.14)),
        (0.0, 12.176, None),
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
print(json.dumps(out))
