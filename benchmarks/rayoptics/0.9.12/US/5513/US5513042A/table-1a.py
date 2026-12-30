"""Camera lens with room for a converter, 29.1 mm f/3.6, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9
    1: (13.37911,),
    2: (16.36472,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.2866, -0.0003741, 1.574e-05, -3.192e-07, -9.25e-09),
    9: (-0.1169, -0.0002243, 3.084e-06, -7.35e-08, -1.943e-10),
}  # fmt: skip


def rows(d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (9.033, 1.976, 1.734),  # 1
        (16.448, 0.966, None),
        (-21.61, 0.8, 1.84666),
        (90.55, 1.272, None),
        (28.794, 1.69, 1.8045),  # 5
        (-23.782, 0.5, None),
        (0.0, 6.643, None),
        (-6.208, 2.0, 1.49154),
        (-10.925, d9, None),  # 9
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
