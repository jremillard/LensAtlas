"""Two-lens aspheric bar code reader lens, 21.15 mm, f/10.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.2906, -0.00015274, 2.3856e-06, -4.1937e-07, -5.7617e-08),
    2: (3.4085, -0.00091084, -0.00035453, 8.6884e-17, 3.4131e-20),
    4: (3.4085, 0.00091084, 0.00035453, -8.6884e-17, -3.4131e-20),
    5: (0.2906, 0.00015274, -2.3856e-06, 4.1937e-07, 5.7617e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.5094, 3.75, 1.4892),  # 1
    (4.8377, 1.4571, None),
    (0.0, 1.4571, None),
    (-4.8377, 3.75, 1.4892),
    (-4.5094, 23.448, None),  # 5
    (0.0, 0.7, 1.514),
    (0.0, 0.0, None),  # 7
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
out["f1"] = focal_length(lens)
print(json.dumps(out))
