"""Zoom lens, 5 elements, 5.239 to 9.071 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (4.851, 2.981, 0.5),
    2: (2.962, 4.87, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-6.651, -0.01776137, 0.002587407, -0.0001600197, 2.851552e-06),
    2: (-7.7294, -0.003499917, 0.0001190527, 0.0003367767, -2.86085e-05),
    7: (-1.0, -0.02159358, -0.009661138, -0.0036002, 0.001654988),
    8: (2.3876, -3.432277e-05, -0.013457811, 0.002400977, 2.62352e-05),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-7.549, 0.6, 1.491),  # 1
        (3.68, d2, None),
        (2.588, 2.014, 1.713),
        (-5.913, 0.412, None),
        (-2.721, 0.6, 1.805),  # 5
        (23.966, 0.199, None),
        (3.904, 0.72, 1.521),
        (5.156, d8, None),
        (10.529, 1.243, 1.602),
        (-625.866, 0.6, None),  # 10
        (0.0, 0.3, 1.517),
        (0.0, d12, None),  # 12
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
print(json.dumps(out))
