"""Lens that images the reticle masking blades, 4.444 times larger, 248 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.33  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 55.24  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.00640071, 3.47156e-08, 8.02432e-14, -7.69512e-18, 1.57667e-22, 0.0),
    10: (0.00104108, 4.31697e-08, -5.64977e-14, -1.25201e-17, 4.86357e-22, 0.0),
    16: (0.00121471, -9.91033e-08, -1.3079e-12, -4.14621e-15, 2.00482e-18, -3.92671e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-38.258, 46.424, 1.50839),  # 1
    (-66.551, 0.633, None),
    (881.696, 45.341, 1.50839),
    (-190.791, 0.924, None),
    (374.111, 47.958, 1.50839),  # 5
    (-287.518, 222.221, None),
    (0.0, 17.9, None),
    (0.0, 79.903, None),
    (164.908, 52.35, 1.50839),
    (-1246.141, 27.586, None),  # 10
    (280.226, 19.58, 1.50839),
    (114.495, 133.941, None),
    (0.0, 365.253, None),
    (-216.48, 12.551, 1.50839),
    (-113.446, 1.399, None),  # 15
    (-329.056, 10.797, 1.50839),
    (-552.687, 60.0, None),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
