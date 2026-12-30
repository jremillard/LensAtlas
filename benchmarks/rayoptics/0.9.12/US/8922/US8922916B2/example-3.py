"""Magnifying endoscope objective, 9 elements, 1 to 1.58 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d9, d10, d13
    1: (0.957, 0.135, 0.109, 1.195),
    2: (0.211, 0.88, 0.948, 0.356),
}


def rows(d7, d9, d10, d13):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (7.285, 0.328, 1.883),  # 1
        (0.821, 0.469, None),
        (0.0, 0.219, 1.6889),
        (0.0, 0.157, None),
        (-8.811, 0.255, 1.9108),  # 5
        (0.855, 0.885, 1.4388),
        (-1.102, d7, None),
        (3.929, 0.483, 1.4875),
        (-1.343, d9, None),
        (0.0, d10, None),  # 10
        (0.0, 0.548, 1.8052),
        (-0.602, 0.219, 1.9108),
        (3.112, d13, None),
        (1.563, 0.985, 1.5182),
        (-8.442, 0.145, None),  # 15
        (4.482, 0.91, 1.4388),
        (-1.06, 0.291, 1.9229),
        (-2.966, 0.892, None),
        (0.0, 2.331, 1.5592),
        (0.0, 0.219, 1.5163),  # 20
        (0.0, 0.0, None),  # 21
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
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
