"""Zoom lens, 12 elements, 5.9 to 56 mm, f/2.8 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d15, d20, d22
    1: (1.13, 21.95, 13.19, 0.8, 3.91),
    2: (13.06, 10.02, 9.5, 4.48, 3.91),
    3: (21.18, 1.9, 12.62, 1.36, 3.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, -1.986e-05, 3.505e-06, -1.4359e-07, 1.8922e-09),
    13: (-1.0, 2.1211e-05, 4.3985e-07, 0.0, 0.0),
    16: (-1.0, -8.2687e-05, 4.3301e-07, -1.5115e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (44.042, 1.4, 1.84666),  # 1
        (27.472, 5.82, 1.43875),
        (-120.611, 0.1, None),
        (25.064, 3.78, 1.72916),
        (81.239, d5, None),  # 5
        (100.057, 1.0, 1.8502),
        (7.22, 2.59, None),
        (-13.466, 2.01, 1.80518),
        (-6.943, 0.9, 1.883),
        (17.219, 0.12, None),  # 10
        (14.736, 2.32, 1.76182),
        (-23.771, d12, None),
        (11.881, 2.46, 1.43426),
        (-11.599, 1.0, 1.60342),
        (-50.091, d15, None),  # 15
        (15.761, 3.08, 1.58913),
        (-32.685, 6.44, None),
        (21.123, 1.0, 1.84666),
        (6.908, 3.0, 1.51742),
        (51.36, d20, None),  # 20
        (0.0, 2.0, 1.51633),
        (0.0, d22, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
