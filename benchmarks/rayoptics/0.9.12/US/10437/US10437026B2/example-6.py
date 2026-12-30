"""Zoom lens, 13 elements, 18.5 to 53.4 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.92  # no value depends on it

POSITIONS = {  # d7, d12, d18, d23
    1: (33.24, 0.9, 11.53, 39.065772),
    2: (9.81, 5.63, 6.8, 53.149426),
    3: (1.35, 9.06, 3.37, 71.225611),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.0631e-05, 4.2621e-08, -6.239e-11, 3.771e-13),
}  # fmt: skip


def rows(d7, d12, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (131.712, 1.9, 1.54),  # 1
        (15.971, 0.2, 1.5539),
        (13.618, 9.7, None),
        (87.982, 1.3, 1.5168),
        (25.7, 1.2, None),  # 5
        (22.185, 3.2, 1.7283),
        (38.952, d7, None),
        (23.434, 1.0, 1.7552),
        (13.559, 4.1, 1.5168),
        (-130.808, 0.1, None),  # 10
        (36.669, 2.2, 1.5182),
        (-206.683, d12, None),
        (0.0, 4.2, None),
        (-32.479, 2.4, 1.795),
        (-11.321, 1.3, 1.72),  # 15
        (368.302, 1.0, None),
        (150.0, 1.5, 1.7432),
        (47.176, d18, None),
        (-314.793, 3.2, 1.5168),
        (-24.314, 0.2, None),  # 20
        (57.333, 4.8, 1.5168),
        (-18.137, 1.0, 1.7552),
        (-60.079, d23, None),  # 23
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
