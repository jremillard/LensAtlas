"""Infrared lens with four plastic lenses, 4 elements, 2.12 mm, f/1.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.94761, -0.055368, 0.23137, -0.48689, 0.55812, -0.8867, 0.44479),
    4: (8.8141, 0.025249, -0.047956, -0.89433, 1.6367, -1.1771, 0.30685),
    5: (-0.52281, 0.3492, -0.11737, -0.31405, 1.5572, -1.6281, 0.55967),
    6: (-0.39399, 0.35463, 0.04198, -0.59352, 2.3114, -2.5374, 0.84827),
    7: (1.5911, 0.19892, -0.4751, 0.40576, 0.38307, 0.28642, -0.69064),
    8: (-1.4492, -0.073689, 0.28784, -1.14, 2.8498, -2.8462, 1.3082),
    9: (-16.025, -0.12826, -0.11695, 0.42813, -0.83786, 0.77928, -0.27752),
    10: (-6.2754, -0.097963, -0.026043, -0.037361, 0.057882, -0.022174, -0.0026406),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.12, None),  # 1
    (0.0, -0.12, None),
    (1.375, 0.608, 1.6229),
    (13.033, 0.172, None),
    (-1.323, 0.275, 1.6229),  # 5
    (-1.325, 0.207, None),
    (-2.008, 0.32, 1.6229),
    (-1.362, 0.029, None),
    (1.524, 0.307, 1.6229),
    (1.104, 0.446, None),  # 10
    (0.0, 0.21, 1.51),
    (0.0, 0.45, None),  # 12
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
