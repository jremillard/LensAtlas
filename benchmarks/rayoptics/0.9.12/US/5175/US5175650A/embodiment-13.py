"""Endoscope objective, 4 elements, 1 mm, f/4.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, 0.016198, -0.00013555),
    6: (0.0, 0.018395, -0.0051972),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.9649, 0.6251, 1.51633),  # 1
    (0.7064, 0.5202, None),
    (0.0, 1.3014, 1.51633),
    (0.0, 0.2287, None),
    (-4.1941, 1.1762, 1.883),  # 5
    (-1.8012, 0.2733, None),
    (3.381, 0.662, 1.84666),
    (1.4568, 1.7429, 1.58913),
    (-2.1536, 0.2084, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.4, None),
    (0.0, 1.4, 1.51633),
    (0.0, -0.035247, None),  # 13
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
