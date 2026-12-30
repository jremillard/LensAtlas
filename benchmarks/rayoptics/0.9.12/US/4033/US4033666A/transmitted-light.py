"""US4033666A: zoom illuminator for transmitted light. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 0.96  # no value depends on it
DISTANCE = 5.0  # of the object

POSITIONS = {  # d6, d10
    1: (10.55, 56.25),
    2: (25.55, 41.25),
    3: (49.55, 17.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.99341, -5.0246e-05, -4.3451e-06, 1.1169e-07, -5.745e-10),
    5: (-0.9817, -5.9858e-05, -4.4852e-06, 1.0981e-07, -6.0834e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 5.0, 1.523),  # 1
        (-9.173, 0.1, None),
        (0.0, 5.5, 1.523),
        (-11.185, 0.1, None),
        (15.612, 5.5, 1.523),  # 5
        (-123.354, d6, None),
        (13.48, 4.0, 1.523),
        (0.0, 7.0, None),
        (0.0, 4.0, 1.523),
        (-16.0, d10, None),  # 10
        (0.0, 10.0, None),
        (105.05, 7.5, 1.786),
        (38.25, 20.0, 1.588),
        (-48.5, 52.0, None),
        (49.75, 12.0, 1.498),  # 15
        (-240.07, 65.0, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_collector"] = magnification(lens)
out["image_1"] = None  # this program cannot calculate it
out["image_2"] = None  # this program cannot calculate it
print(json.dumps(out))
