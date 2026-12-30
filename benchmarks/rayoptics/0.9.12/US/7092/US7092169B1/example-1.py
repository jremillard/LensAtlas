"""Tenfold zoom lens, f = 1 to 10 mm (scaled). RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d21
    1: (0.306, 4.0967, 1.7992, 1.5444),
    2: (2.637, 1.3752, 0.1945, 3.1478),
    3: (3.8624, 0.5093, 0.1657, 3.1857),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00649387, 0.0126541, -0.00549496, 0.00097763),
    11: (0.0, -0.0616536, -0.0216113, -0.00476662, -0.0238882),
    16: (0.0, -0.0146421, -0.00799711, -0.00155952, 0.0117097),
}  # fmt: skip


def rows(d5, d11, d15, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (9.532, 0.204, 1.7552),  # 1
        (4.092, 0.848, 1.6968),
        (51.746, 0.025, None),
        (4.793, 0.548, 1.6968),
        (12.705, d5, None),  # 5
        (-29.608, 0.132, 1.58913),
        (0.938, 0.695, None),
        (-8.802, 0.119, 1.58913),
        (1.422, 0.424, 1.78472),
        (16.002, 0.005, 1.52),  # 10
        (3.383, d11, None),
        (0.0, 0.102, None),
        (2.767, 0.339, 1.58913),
        (-1.357, 0.119, 1.70154),
        (-7.846, d15, None),  # 15
        (4.982, 0.005, 1.52),
        (5.177, 0.373, 1.62041),
        (-3.995, 0.036, None),
        (1.359, 0.39, 1.6516),
        (336.4, 0.119, 1.6727),  # 20
        (0.953, d21, None),
        (-17.554, 0.305, 1.48749),
        (-2.492, 0.104, None),
        (0.0, 0.17, 1.5168),
        (0.0, 0.2534646, None),  # 25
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
