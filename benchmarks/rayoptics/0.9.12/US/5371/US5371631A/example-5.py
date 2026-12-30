"""Zoom lens, 9 elements, 21.06 to 34.93 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d18
    1: (1.0, 10.57, 4.354595),
    2: (1.721, 4.968, 14.377527),
    3: (1.185, 1.0, 26.349962),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, 5.8865e-05, 1.8619e-07, 1e-09),
    16: (0.0, -2.2549e-05, 3.6012e-08, 1.8034e-09),
}  # fmt: skip


def rows(d7, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (71.1669, 1.436, 1.618),  # 1
        (12.9482, 3.288, None),
        (20.6727, 6.249, 1.7495),
        (248.0873, 2.653, None),
        (-114.363, 3.284, 1.75084),  # 5
        (24.0534, 3.402, 1.755),
        (195.9447, d7, None),
        (27.3467, 1.973, 1.6968),
        (-27.3019, 0.355, None),
        (-15.7135, 2.418, 1.59551),  # 10
        (94.0988, 0.129, None),
        (0.0, 1.0, None),
        (118.4976, 3.321, 1.6968),
        (-14.6767, d14, None),
        (-26.0254, 2.559, 1.6583),  # 15
        (-16.1982, 3.454, None),
        (-11.393, 1.7, 1.67),
        (-129.4054, d18, None),  # 18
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
