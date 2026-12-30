"""Miniature camera lens, 3 elements, 3.7 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.990592, -0.0225054, -0.0454899, 0.0463515, -0.0469035),
    3: (-7.09828, -0.254234, 0.106505, 0.0298728, -0.0367516),
    4: (-3.93497, -0.312939, 0.362234, -0.157703, 0.0219663),
    5: (1.41211, -0.0514026, 0.0820506, -0.0241747, 0.00373633),
    6: (-4.37315, -0.0250635, -0.000773309, 0.00134337, -0.000433101),
    7: (-0.822941, -0.0601651, 0.00912086, -0.00139839, 3.10504e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.47, None),  # 1
    (2.364, 1.45, 1.58913),
    (-1.041, 0.18, None),
    (-0.658, 0.8, 1.81474),
    (-4.29, 0.3, None),  # 5
    (1.107, 1.1, 1.58313),
    (2.255, 1.6, None),  # 7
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
