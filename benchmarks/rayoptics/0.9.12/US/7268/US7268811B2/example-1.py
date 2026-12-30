"""Zoom lens, 9 elements, 28.9 to 101.34 mm, f/3.94 to 5.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d14, d18
    1: (3.2, 19.43, 6.88, 39.945914),
    2: (13.45, 10.32, 3.12, 52.251887),
    3: (32.71, 2.6, 0.8, 64.596114),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (4.95456, 6.51495e-05, 3.35704e-07, -6.10368e-10, 4.11143e-12),
}  # fmt: skip


def rows(d3, d9, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (54.954, 7.56, 1.696797),  # 1
        (-156.182, 2.1, 1.84666),
        (491.197, d3, None),
        (186.82, 1.4, 1.743198),
        (14.409, 5.33, None),  # 5
        (-55.736, 1.1, 1.712995),
        (32.14, 0.12, None),
        (24.075, 3.39, 1.84666),
        (589.61, d9, None),
        (0.0, 0.4, None),  # 10
        (36.407, 2.41, 1.696797),
        (-67.562, 0.41, None),
        (-33.746, 1.0, 1.84666),
        (-259.038, d14, None),
        (18.494, 4.31, 1.48749),  # 15
        (-58.235, 9.2, None),
        (-26.938, 1.8, 1.58306),
        (-46.439, d18, None),  # 18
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
