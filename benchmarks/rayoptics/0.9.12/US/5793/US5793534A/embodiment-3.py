"""Zoom lens, embodiment 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (7.3238, 8.9902, 6.517),
    2: (1.0, 1.4935, 35.367),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-53.2781649861, 0.0002242320729734, -3.550688514092e-06, 6.18455124583e-08, -5.402275794954e-10),
    15: (-4.107735282, -6.44580748054e-05, 5.146262421728e-08, 3.599939226604e-10, 9.369256125103e-13),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-1700.958, 1.5, 1.69968),  # 1
        (22.085, 1.94, None),
        (31.806, 3.09, 1.84666),
        (-529.687, d4, None),
        (24.852, 4.5, 1.58913),  # 5
        (-12.191, 2.46, 1.8061),
        (32.887, 1.5, None),
        (0.0, 1.38, None),
        (-40.56, 1.16, 1.80518),
        (-68.71, 0.13, None),  # 10
        (-62.244, 1.49, 1.702),
        (-19.435, 0.52, None),
        (90.203, 2.0, 1.84666),
        (30.681, 4.97, 1.72916),
        (-19.461, d15, None),  # 15
        (-64.563, 2.5, 1.84666),
        (-26.336, 0.77, None),
        (-67.388, 1.5, 1.8045),
        (53.23, 6.07, None),
        (-14.13, 1.56, 1.8042),  # 20
        (-43.836, d21, None),  # 21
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
print(json.dumps(out))
