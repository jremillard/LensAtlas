"""Zoom lens, 7 elements, 28.98 to 53.84 mm, f/4.63 to 7.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (7.55, 9.984108),
    2: (2.85, 33.795128),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.68304647, 0.00014893935, 1.8858483e-06, -5.4474482e-08, -9.6623714e-10),
    2: (0.0010702, 0.00044879218, 5.1685176e-06, 7.6598626e-08, -1.5885633e-09),
    9: (-0.10705722, 0.00019929142, 3.1515057e-06, 7.1395412e-09, -1.5814644e-11),
    10: (-6.07e-05, 5.7075468e-05, 9.1008351e-07, 2.4013161e-08, -1.4017132e-10),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-22.739, 1.42, 1.80247),  # 1
        (499.99, 0.93, None),
        (384615.385, 1.1, 1.57427),
        (16.563, 2.54, 1.59401),
        (-34.258, 0.75, None),  # 5
        (50.0, 3.08, 1.48749),
        (-9.256, 0.8, None),
        (0.0, d8, None),
        (-59.739, 1.8, 1.4902),
        (-88.981, 0.4, None),  # 10
        (-58.092, 1.85, 1.77517),
        (-34.854, 3.42, None),
        (-7.741, 1.1, 1.80165),
        (-22.328, d14, None),  # 14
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
