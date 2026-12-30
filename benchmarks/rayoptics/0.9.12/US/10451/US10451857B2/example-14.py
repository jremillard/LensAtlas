"""Projection zoom lens, 14 elements, 17.4 to 26 mm, f/2.55 to 3.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.87  # no value depends on it

POSITIONS = {  # d6, d13, d15, d20, d27
    1: (4.46, 9.06, 14.14, 1.2, 32.451),
    2: (10.37, 2.81, 7.1, 1.88, 39.119),
    3: (11.42, 0.8, 0.8, 2.6, 45.578),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 9.1976e-05, -1.6912e-07, 2.952e-10, -3.4793e-14, -5.7651e-16, 8.8935e-19, 5.168e-22),
    4: (0.0, 8.9736e-05, -6.829e-08, -8.3196e-11, 9.9024e-13, 9.5367e-16, -1.1617e-17, 3.0904e-20),
    27: (0.0, 9.7865e-06, -4.2607e-09, -2.104e-10, -5.3707e-13, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d20, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (34.028, 3.0, 1.84666),  # 1
        (24.653, 6.07, None),
        (-39.725, 4.0, 1.53159),
        (-63.07, 9.46, None),
        (1247.552, 3.0, 1.84666),  # 5
        (31.613, d6, None),
        (896.956, 6.0, 2.0027),
        (-51.018, 1.74, None),
        (-59.9, 1.6, 1.51823),
        (42.794, 4.15, None),  # 10
        (-45.349, 2.24, 1.84666),
        (-40.891, 1.6, 1.78472),
        (-133.908, d13, None),
        (185.536, 3.62, 1.78472),
        (-92.303, d15, None),  # 15
        (30.73, 4.05, 1.6779),
        (196.964, 11.49, None),
        (20.102, 4.68, 1.497),
        (0.0, 0.53, None),
        (0.0, d20, None),  # 20
        (0.0, 1.7, 1.834),
        (11.904, 5.15, 1.497),
        (-66.242, 2.15, None),
        (-19.21, 1.97, 1.762),
        (-40.059, 0.51, None),  # 25
        (79.94, 4.04, 1.48749),
        (-24.319, d27, None),
        (0.0, 1.0, 1.5168),
        (0.0, 0.0, None),  # 29
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
