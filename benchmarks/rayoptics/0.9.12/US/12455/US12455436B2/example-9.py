"""Wide-angle lens, 4 elements, 0.241 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.012  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-895953.0, 8.97834, 68.8544, -3527.64, 41293.9, -168946.0),
    4: (-30.009, 893.183, -194671.0, 38732700.0, -4002190000.0, 176454000000.0),
    9: (-0.083468, 15.4201, 5184.77, -715389.0, 49992800.0, -806671000.0),
    13: (-1093.23, -76.1975, 7215.42, -429188.0, 12839700.0, -149959000.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.1789, 0.066, 1.63048),  # 1
    (0.0, 0.1, 2.1042),
    (0.0, 0.045, 1.52),
    (0.1309, 0.102, None),
    (0.0, 0.0, 1.59),  # 5
    (0.0, 0.0, 1.5168),
    (0.0, 0.1, 2.1042),
    (0.0, 0.109, 1.52),
    (-0.1437, 0.03, None),
    (0.0, 0.0, 1.5101),  # 10
    (0.0, 0.1, 1.5168),
    (0.0, 0.065, 1.52),
    (-0.6293, 0.03, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.024549, None),  # 15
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
