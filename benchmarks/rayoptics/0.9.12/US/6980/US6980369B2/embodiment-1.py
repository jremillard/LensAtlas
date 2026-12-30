"""Zoom lens, 5 elements, 2.47 to 4.76 mm, f/2.9 to 4.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.12  # no value depends on it

POSITIONS = {  # d5, d9, d12, d14
    1: (5.122, 1.0, 1.834, 1.058243),
    2: (2.693, 4.243, 1.02, 1.064962),
    3: (1.323, 5.924, 0.709, 1.058345),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.3181748, 0.0004459738, -2.997761e-05, 1.056667e-05, -6.845855e-07),
    11: (3.1598439, 0.0001051034, 2.038691e-05, 1.32926e-06, 1.077672e-07),
    12: (-106.0, 0.0002045692, 0.0002943509, 7.675596e-07, 9.345067e-08),
}  # fmt: skip


def rows(d5, d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (9.786, 1.25, 1.50914),  # 1
        (3.126, 1.85, None),
        (14.452, 5.22, 1.50914),
        (9.88, 0.2, None),
        (0.0, d5, None),  # 5
        (0.0, 0.0, None),
        (6.12, 1.6, 1.63854),
        (-8.645, 0.0, None),
        (0.0, d9, None),
        (0.0, 0.0, None),  # 10
        (7.664, 1.2, 1.50914),
        (-13.434, d12, None),
        (0.0, 1.2, 1.5168),
        (0.0, d14, None),  # 14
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
