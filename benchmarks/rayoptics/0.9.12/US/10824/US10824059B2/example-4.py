"""Projection system with a curved mirror, 8 lenses, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.14  # no value depends on it

POSITIONS = {  # d13, d15, d17, d18
    1: (8.649, 6.889, 71.184, -376.756),
    2: (8.3, 7.033, 71.389, -306.393),
    3: (8.972, 6.725, 71.025, -501.541),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    5: (0.0, -1.6097e-05, 3.9511e-08, 1.1967e-10, 1.4798e-12, 0.0, 0.0),
    6: (0.0, 6.2859e-05, 4.8403e-08, 9.2184e-10, -5.6495e-12, 0.0, 0.0),
    14: (0.0, 0.00010403, -3.3133e-06, 1.3741e-09, 0.0, 0.0, 0.0),
    15: (0.0, 0.00029044, -5.2525e-06, 1.4807e-08, 0.0, 0.0, 0.0),
    16: (30.60944, 4.2739e-06, -3.9946e-07, 1.4408e-08, -1.0827e-10, 2.6614e-13, 0.0),
    17: (0.0, -0.00026911, 1.8068e-06, -1.0467e-08, 3.7751e-11, -7.5006e-14, 0.0),
    18: (-0.80891, 2.1462e-06, -2.0677e-09, 1.7429e-12, -9.6782e-16, 2.6821e-19, -3.0315e-23),
}  # fmt: skip


def rows(d13, d15, d17, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 22.92, 1.51633),  # 1
        (0.0, 1.0, None),
        (17.084, 6.0, 1.497),
        (43.4, 0.2, None),
        (14.486, 6.678, 1.497),  # 5
        (-189.534, 5.246, None),
        (21.957, 5.0, 1.497),
        (-11.622, 1.2, 2.001),
        (-84.761, 4.974, None),
        (0.0, 6.0, None),  # 10
        (-67.913, 1.0, 1.95375),
        (23.369, 3.0, 1.84666),
        (-27.528, d13, None),
        (12.017, 2.0, 1.53116),
        (14.944, d15, None),  # 15
        (-70.187, 2.0, 1.53116),
        (17.198, d17, None),
        (-32.821, d18, "mirror"),  # 18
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
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
