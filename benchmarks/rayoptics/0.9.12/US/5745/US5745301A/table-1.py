"""Small zoom lens for an electronic camera, 3.81-6.49 mm, F/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (6.123, 0.0, 3.52208),
    2: (4.484, 1.2, 3.90117),
    3: (2.736, 2.026, 4.82045),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 0.00015125, 6.0814e-06, 1.3343e-07, -1.1696e-10, -1.8823e-11, 0.0),
    4: (-1.0, 0.0091628, 0.0014307, 0.00033105, 0.00015987, 2.5426e-06, 7.5636e-06),
    5: (0.0, -0.0065629, 0.0021341, 0.00082481, -0.00030731, -0.00027285, 6.4932e-05),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (10.6068, 2.94249, 1.59142),  # 1
        (2.8047, d2, None),
        (2.7212, 3.09514, 1.48914),
        (9.2271, d4, None),
        (4.869, 2.53252, 1.59142),  # 5
        (127.0755, d6, None),  # 6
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
