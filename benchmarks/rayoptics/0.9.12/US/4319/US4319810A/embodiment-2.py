"""Copying lens, 8 elements, 99.99 to 100.07 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d12
    1: (1.239, 1.762, 88.49945),
    2: (1.429, 1.572, 98.74275),
    3: (1.953, 1.048, 129.4372),
}


def rows(d3, d9, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (24.354, 8.432, 1.62541),  # 1
        (-192.942, 2.0, 1.52928),
        (18.122, d3, None),
        (28.298, 1.191, 1.51871),
        (12.406, 3.811, 1.50038),  # 5
        (42.4, 6.67, None),
        (-42.4, 3.811, 1.50038),
        (-12.406, 2.477, 1.51871),
        (-26.607, d9, None),
        (-18.122, 2.0, 1.52928),  # 10
        (192.942, 8.623, 1.62541),
        (-25.363, d12, None),  # 12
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_design"] = focal_length(lens)
print(json.dumps(out))
