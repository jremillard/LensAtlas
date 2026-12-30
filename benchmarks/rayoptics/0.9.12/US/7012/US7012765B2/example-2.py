"""Camera lens, 4 elements, 4.65 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (45.7833, -0.0560287, -0.00767818, -0.0513585, 0.0, 0.0),
    2: (0.29564, 0.0182739, -0.00557093, 0.00832102, 0.0, 0.0),
    3: (-0.486482, 0.0894269, -0.00522611, 0.0174987, 0.0, 0.0),
    6: (-3.66691, -0.0488712, 0.0187423, -0.00438942, 0.000683955, -4.79752e-05),
    7: (-1.37001, -0.0402812, 0.00437933, -0.000721601, 0.000103046, -1.30196e-05),
    8: (-1.74223, -0.0436482, 0.00511354, -0.000407482, -3.85195e-06, 8.75808e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.866, 1.3, 1.525),  # 1
    (-1.483, 0.62, None),
    (-1.055, 0.68, 1.583),
    (-12.187, 0.18, None),
    (-12.187, 1.3, 1.525),  # 5
    (-1.966, 0.15, None),
    (2.126, 0.75, 1.525),
    (1.97, 1.17, None),
    (0.0, 0.47, 1.5488),
    (0.0, 0.2, None),  # 10
    (0.0, 0.3, 1.51633),
    (0.0, 0.6948953, None),  # 12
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
