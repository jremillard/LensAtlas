"""Projection system with three curved mirrors, 7 lenses, f/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.5897, 2.728e-07, 7.19e-11, -1.618e-14, 1.765e-18),
    16: (-5.793, -1.411e-07, 3.076e-11, -2.764e-15, 1.107e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (50.03, 5.15, 1.583),  # 1
    (357.37, 11.64, None),
    (26.03, 8.0, 1.595),
    (612.87, 2.5, 1.728),
    (53.94, 3.05, None),  # 5
    (0.0, 3.35, None),
    (61.17, 2.0, 1.72),
    (16.25, 10.0, 1.595),
    (-29.03, 4.0, None),
    (-14.6, 2.0, 1.772),  # 10
    (-23.22, 8.26, None),
    (-55.29, 6.43, 1.569),
    (-23.71, 85.81, None),
    (-68.63, -74.45, "mirror"),
    (208.85, 43.18, "mirror"),  # 15
    (154.66, -354.2, "mirror"),  # 16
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
