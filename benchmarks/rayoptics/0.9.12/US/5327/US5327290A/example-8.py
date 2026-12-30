"""Zoom lens, 4 elements, 39.3 to 86.6 mm, f/3.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (10.766, 11.022583),
    2: (5.804, 27.51649),
    3: (2.495, 51.735357),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.05548, -0.00015559, -5.1681e-07, -5.1738e-09, 2.4615e-10, -3.6511e-12),
    2: (-0.01455, -0.00011309, -6.6474e-08, 4.3833e-09, 2.5242e-11, 9.0965e-14),
    4: (0.219, 4.5339e-05, 1.583e-07, 5.1464e-10, 1.1085e-12, -2.8678e-14),
    5: (-0.02323, 5.173e-05, -9.1612e-08, 5.9152e-09, -3.4323e-11, 2.0409e-14),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (64.806, 3.78, 1.84666),  # 1
        (30.499, 3.925, None),
        (48.115, 4.276, 1.5168),
        (-13.09, d4, None),
        (-184.203, 3.814, 1.5834),  # 5
        (-66.941, 6.076, None),
        (-11.248, 1.044, 1.7425),
        (-51.612, d8, None),  # 8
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
