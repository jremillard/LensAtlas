"""Zoom viewfinder, angular magnification 0.38 to 1.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (2.427, 15.851, 4.784),
    2: (6.976, 9.768, 6.312),
    3: (5.265, 2.0, 15.801),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1259317024, 0.0001858315927066, -1.176991788014e-06, 1.886002009861e-08, -2.447207585676e-10),
    4: (-2.870085435, -0.0002833107450246, -1.400536083201e-05, 1.684781521962e-06, -4.876036237906e-08),
    5: (-19.84507564, 0.0006639650285635, -3.759975800986e-05, 1.276614221524e-06, -1.946339968041e-08),
    12: (-6.890823958, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.64, 1.49176),  # 1
        (-13.966, d2, None),
        (-10.468, 1.0, 1.49176),
        (9.441, d4, None),
        (13.057, 3.5, 1.49176),  # 5
        (-10.842, d6, None),
        (0.0, 11.0, None),
        (14.643, 4.5, 1.49176),
        (0.0, 4.8, None),
        (0.0, 25.4, 1.49176),  # 10
        (0.0, 2.45, None),
        (25.849, 2.85, 1.49176),
        (-23.123, 17.0, None),
        (0.0, 0.0, None),  # 14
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


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
