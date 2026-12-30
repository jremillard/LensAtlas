"""Camera lens, 4 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0078, 1.3713, -2.5627, 1.5493, 21.276),
    2: (-1.1836, 0.8289, -1.487, -14.19, 105.25),
    6: (-3.1934, 1.5808, -7.6329, 22.96, -109.53),
    7: (-0.9058, 2.2712, -2.8133, 9.0543, 17.471),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-0.3802, 0.287, 1.58362),  # 1
    (-0.4294, 0.307, None),
    (0.0, 0.071, None),
    (-36.2435, 0.634, 1.43875),
    (-0.523, 0.181, None),  # 5
    (-1.6085, 0.272, 1.58362),
    (-2.2493, 0.711, None),
    (0.0, 0.1, 1.5168),
    (0.0, 0.00455193, None),  # 9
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
