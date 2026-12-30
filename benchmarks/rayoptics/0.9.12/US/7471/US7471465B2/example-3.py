"""Small wide-angle lens, 3 elements, 1.24 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.01126, 0.003624, 0.002353, -0.0005696),
    2: (-3.878, -0.008422, -0.03357, 0.07859, -0.03712),
    3: (0.4022, -0.01478, 0.004768, 0.04414, -0.03131),
    6: (0.0282, -0.1759, 0.1753, -2.536, 7.378),
    7: (-1.4571, 0.09776, -0.0005552, 0.0296, 0.03433),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.992, 0.7, 1.5251),  # 1
    (1.645, 0.1, None),
    (2.147, 2.616, 1.6073),
    (3.053, 0.05, None),
    (0.0, 0.05, None),  # 5
    (1.028, 2.553, 1.5251),
    (-1.038, 0.79, None),
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 9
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
