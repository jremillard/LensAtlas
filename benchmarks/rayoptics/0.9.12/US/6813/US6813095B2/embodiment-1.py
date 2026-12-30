"""Two-lens phone camera lens. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.989835, 0.000130777, 0.0469131, -0.0595449, 0.0318246),
    2: (2.652753, 0.0706296, -0.7512, 3.15965, -7.80125),
    4: (0.0, -0.132464, 0.315963, -0.0281043, 0.747579),
    5: (-1.991559, -0.174528, -0.0395452, 0.0548341, -0.0570755),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.42888, 0.8, 1.583),  # 1
    (1.06418, 0.258407, None),
    (0.0, 0.113172, None),
    (-3.05437, 1.5, 1.491),
    (-1.01521, 2.311178, None),  # 5
    (0.0, 0.5, 1.5168),
    (0.0, 0.5, None),  # 7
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
