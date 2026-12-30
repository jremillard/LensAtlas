"""Camera lens, 14 elements, 34 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11, d12, d19
    1: (2.25, 11.29, 8.92, 2.0),
    2: (6.43, 7.11, 4.67, 6.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -4.97076e-06, 3.30627e-09, 2.12404e-11, -4.09579e-15, 8.64092e-17),
    19: (0.0, 3.12399e-06, 4.44051e-09, 1.9681e-11, 3.1913e-15, 1.15698e-16),
}  # fmt: skip


def rows(d9, d11, d12, d19):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (92.543, 1.3, 1.48749),  # 1
        (28.922, 10.96, None),
        (-36.379, 1.22, 1.51742),
        (50.223, 3.55, None),
        (61.042, 13.56, 1.76385),  # 5
        (-27.661, 1.3, 1.85478),
        (-54.624, 0.19, None),
        (52.026, 5.07, 2.00069),
        (-946.627, d9, None),
        (95.124, 1.5, 1.77047),  # 10
        (47.562, d11, None),
        (0.0, d12, None),
        (-28.511, 5.23, 1.497),
        (-17.984, 1.0, 1.77047),
        (-246.706, 2.42, None),  # 15
        (66.332, 7.83, 1.497),
        (-31.411, 0.19, None),
        (171.715, 5.5, 1.854),
        (-50.789, d19, None),
        (93.764, 9.02, 1.788),  # 20
        (-29.378, 1.25, 1.77047),
        (36.043, 8.36, None),
        (-33.721, 1.19, 1.6134),
        (60.722, 9.69, 2.00069),
        (-47.682, 13.5, None),  # 25
        (0.0, 1.0, 1.51633),
        (0.0, 1.0, None),  # 27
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
print(json.dumps(out))
