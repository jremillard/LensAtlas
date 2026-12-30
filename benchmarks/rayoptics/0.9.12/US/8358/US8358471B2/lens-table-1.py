"""Zoom lens, 8 elements, 5.72 to 38.27 mm, f/3.57 to 5.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 0.29  # no value depends on it

POSITIONS = {  # d3, d7, d12, d14, d18
    1: (0.88, 13.8, 5.71, 2.04, 0.440196),
    2: (6.96, 5.04, 8.29, 4.31, 0.428427),
    3: (14.91, 0.76, 14.07, 1.99, 0.377509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (15.6162, 3.00667e-05, 1.70519e-05, -4.65906e-07, 6.2678e-09),
    5: (-1.81813, 0.00152043, 2.4696e-06, 1.57961e-06, -4.73432e-08),
    8: (-1.0, 0.000232462, -5.29122e-06, 0.0, 0.0),
    9: (0.0, 0.000297814, 0.0, 0.0, 0.0),
    13: (0.0, -0.000931562, 9.66587e-05, -6.62536e-06, 1.10546e-07),
    14: (0.0, -0.00139882, 0.000115129, -7.83441e-06, 1.4085e-07),
}  # fmt: skip


def rows(d3, d7, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (21.214, 0.6, 2.00069),  # 1
        (12.32, 2.55, 1.8042),
        (768.9, d3, None),
        (-26.427, 1.0, 1.8047),
        (4.754, 1.03, None),  # 5
        (6.592, 1.35, 1.94595),
        (11.409, d7, None),
        (4.658, 1.33, 1.58913),
        (-16.578, 0.1, None),
        (4.987, 1.18, 1.6935),  # 10
        (-30.616, 0.4, 1.8061),
        (2.985, d12, None),
        (11.298, 1.8, 1.5147),
        (-97.18, d14, None),
        (0.0, 0.3, 1.5168),  # 15
        (0.0, 0.3, None),
        (0.0, 0.5, 1.5168),
        (0.0, d18, None),  # 18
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
