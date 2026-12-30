"""Zoom lens, 11 elements, 50 to 34 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d23
    1: (2.0, 19.217, -8.5e-05),
    2: (16.249, 10.859, -0.000446),
    3: (37.203, 2.5, 5.5e-05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.0, 3.0729e-06, 1.531e-09, 2.6608e-12, 7.0583e-15),
    19: (0.0, 1.5894e-06, 4.8852e-10, -3.9042e-13, 8.425e-16),
}  # fmt: skip


def rows(d6, d11, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (318.607, 3.3, 1.497),  # 1
        (23.806, 7.3, None),
        (46.016, 4.8, 1.493),
        (52.509, 23.6, None),
        (-25.607, 7.3, 1.62041),  # 5
        (-27.257, d6, None),
        (-364.469, 3.0, 1.80518),
        (79.25, 8.8, 1.67),
        (-79.25, 0.25, None),
        (65.499, 6.2, 1.67),  # 10
        (-818.003, d11, None),
        (0.0, 1.8, None),
        (-157.604, 2.7, 1.7545),
        (61.878, 5.5, 1.80518),
        (574.386, 50.0, None),  # 15
        (333.262, 3.0, 1.84666),
        (50.75, 4.5, None),
        (103.719, 7.5, 1.493),
        (-155.682, 0.3, None),
        (66.646, 12.0, 1.497),  # 20
        (-55.102, 27.929, None),
        (0.0, 35.5, 1.5168),
        (0.0, d23, None),  # 23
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
