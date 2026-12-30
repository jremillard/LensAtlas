"""Miniature camera lens, 3 elements, 4.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.838274, -0.0208837, -0.0402686, 0.0448434, -0.114422),
    3: (-4.05309, -0.116605, -0.00380119, -0.0245288, 0.00875563),
    4: (-2.83282, -0.0795437, 0.0711016, -0.104932, 0.0529961),
    5: (-4.48748, 0.0752732, -0.024779, 0.0106064, -0.00196689),
    6: (-5.20297, 0.0007025, 0.000829486, -9.12678e-05, 4.34274e-06),
    7: (-38.1764, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (2.733, 1.45, 1.58913),
    (-1.226, 0.28, None),
    (-0.751, 1.0, 1.81474),
    (-3.664, 0.37, None),  # 5
    (1.995, 1.4, 1.58313),
    (7.185, 1.94, None),  # 7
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
