"""Camera lens, 11 elements, 28.25 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d21
    1: (2.287, 1.78, 37.025569),
    2: (0.5, 0.535, 42.187369),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (0.0, 2.2416e-05, 2.5421e-08, -5.2061e-11, -6.6652e-14),
}  # fmt: skip


def rows(d4, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (63.1556, 2.2309, 1.83481),  # 1
        (23.4988, 7.4707, None),
        (73.9423, 4.1424, 1.80518),
        (-282.7096, d4, None),
        (80.3451, 1.7526, 1.51633),  # 5
        (22.0225, 7.4954, None),
        (-56.6543, 1.7515, 1.58144),
        (63.1483, 0.15, None),
        (31.8467, 7.2789, 1.816),
        (-29.3807, 1.7445, 1.7552),  # 10
        (-55.6671, d11, None),
        (25.0105, 2.7481, 1.7725),
        (32.1678, 6.2729, None),
        (0.0, 5.6354, None),
        (-16.2897, 1.7981, 1.80518),  # 15
        (-21.9192, 0.8484, None),
        (-33.1947, 1.7817, 1.80518),
        (327.1839, 2.9319, 1.6779),
        (-48.0718, 0.15, None),
        (-693.9452, 5.7211, 1.741),  # 20
        (-22.5323, d21, None),  # 21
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
print(json.dumps(out))
