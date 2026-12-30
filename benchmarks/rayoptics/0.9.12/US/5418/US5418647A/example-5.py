"""Zoom lens, 4 elements, 39.08 to 58.88 mm, f/5.4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8
    1: (23.49, 10.652801),
    2: (18.46, 22.287276),
    3: (15.15, 33.818762),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (4.9595, -0.00010402, -5.8816e-07, 0.0),
    4: (-7.1268, -8.7871e-05, 1.2684e-06, 0.0),
    7: (0.0, -1.7132e-05, -5.2534e-08, 5.1979e-10),
}  # fmt: skip


def rows(d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (51.085, 1.5, 1.583),  # 1
        (27.686, 2.0, None),
        (-15.695, 1.5, 1.583),
        (-21.513, 3.0, None),
        (49.394, 3.0, 1.48749),  # 5
        (-12.98, d6, None),
        (-15.737, 2.0, 1.492),
        (-322.23, d8, None),  # 8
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
