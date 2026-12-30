"""Zoom lens, 5 elements, 23.9 to 48.4 mm, f/5.9 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (7.61, 7.838929),
    2: (3.7, 29.975463),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.525426, -0.0006822857, -3.84737e-06, -4.289756e-07, 5.508285e-10),
    4: (-0.2812211, 4.509014e-06, 7.016549e-06, 7.834742e-08, -2.461998e-10),
    7: (-24.61019, -0.000222226, 3.644828e-05, -1.2515e-06, 2.30473e-08),
    8: (-10.376626, -0.0009912453, 3.500264e-05, -1.037293e-06, 9.313598e-09),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-13.555, 0.9, 1.84665),  # 1
        (-25.721, 1.49, None),
        (120.0, 1.2, 1.49023),
        (1000.0, 1.04, None),
        (26.099, 3.4, 1.48749),  # 5
        (-7.445, d6, None),
        (-20.416, 2.23, 1.49023),
        (-11.676, 2.1, None),
        (-5.944, 1.0, 1.72916),
        (-31.455, d10, None),  # 10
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
print(json.dumps(out))
