"""Infrared panorama camera with a convex and a flat mirror, 3 to 5 µm, 360 degrees around, F/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-3.6846, 1.098427e-07, -6.507585e-12, 3.577287e-16, -2.195198e-20),
    4: (0.0, 2.410438e-06, -1.551227e-09, 1.554067e-12, -6.317443e-16),
    8: (0.0, 3.698039e-06, -4.152369e-09, 4.04644e-12, -1.756613e-15),
    12: (0.0, -1.411479e-05, 1.010757e-07, -6.708733e-10, 2.111344e-12),
    14: (0.0, 9.824823e-07, -1.01681e-08, -9.98415e-12, 2.237693e-13),
    16: (0.0, 6.102374e-06, 4.596928e-09, 1.913262e-10, -1.462943e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.48636, -57.23128, "mirror"),  # 1
    (0.0, 149.06752, "mirror"),
    (159.96158, 12.7, 2.4332),
    (-62.35446, 6.60146, None),
    (-79.67472, 2.54, 1.4097),  # 5
    (47.0662, 102.62362, None),
    (130.09118, 12.7, 2.4332),
    (-79.375, 18.61566, None),
    (-32.13862, 2.54, 1.4097),
    (38.90772, 2.27838, None),  # 10
    (-124.99848, 2.54, 2.252),
    (73.69302, 50.44694, None),
    (34.23412, 5.08, 2.4332),
    (-111.42218, 1.23444, None),
    (-76.55814, 2.54, 2.252),  # 15
    (-1149.6421, 5.59816, None),
    (0.0, 25.4, None),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
