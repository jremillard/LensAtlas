"""Zoom lens, 13 elements, 22.6 to 78 mm, f/4.1 to 6.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24
    1: (1.845, 10.332, 5.3, 33.866503),
    2: (14.591, 3.957, 2.063, 52.620251),
    3: (25.237, 2.0, 1.0, 59.089402),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, -0.00010446, -3.4881e-07, -5.6963e-10, -1.4711e-11, -8.9025e-16),
}  # fmt: skip


def rows(d5, d13, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (69.769, 1.3, 1.8335),  # 1
        (45.196, 6.55, 1.58913),
        (-397.682, 0.1, None),
        (36.176, 4.25, 1.713),
        (44.734, d5, None),  # 5
        (123.224, 1.1, 1.8042),
        (11.538, 4.4, None),
        (-72.748, 0.95, 1.7545),
        (26.505, 0.3, None),
        (17.282, 3.7, 1.75),  # 10
        (-51.639, 0.94, None),
        (-28.103, 1.3, 1.6968),
        (64.162, d13, None),
        (0.0, 0.5, None),
        (21.611, 3.31, 1.62041),  # 15
        (-68.274, 0.11, None),
        (24.544, 4.71, 1.51742),
        (-13.473, 1.36, 1.80741),
        (80.836, d19, None),
        (27.647, 4.82, 1.51823),  # 20
        (-19.138, 1.47, None),
        (1610.591, 0.1, 1.5179),
        (-292.156, 1.4, 1.805),
        (42.444, d24, None),  # 24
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
