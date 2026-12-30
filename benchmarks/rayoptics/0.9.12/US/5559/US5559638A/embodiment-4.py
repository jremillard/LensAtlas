"""Camera lens, 10 elements, 28.46 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d19
    1: (1.892, 2.557, 36.887576),
    2: (0.499, 0.5, 42.037528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 8.7437e-06, 5.6152e-09, 6.7629e-11, -1.6419e-13),
}  # fmt: skip


def rows(d4, d11, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (75.7514, 2.26, 1.804),  # 1
        (24.126, 7.4835, None),
        (85.6536, 3.9, 1.84666),
        (-194.0425, d4, None),
        (37.9213, 1.9, 1.60311),  # 5
        (18.2718, 7.4312, None),
        (-36.9432, 1.8, 1.64769),
        (124.2881, 0.15, None),
        (36.3045, 6.8998, 1.804),
        (-27.7305, 2.0, 1.80518),  # 10
        (-43.5392, d11, None),
        (28.7501, 2.8, 1.804),
        (45.4702, 7.7668, None),
        (0.0, 5.4718, None),
        (-18.4881, 2.5828, 1.84666),  # 15
        (-58.2185, 4.5941, 1.6968),
        (-21.2134, 0.15, None),
        (601.7135, 3.9998, 1.816),
        (-50.7445, d19, None),  # 19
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
print(json.dumps(out))
