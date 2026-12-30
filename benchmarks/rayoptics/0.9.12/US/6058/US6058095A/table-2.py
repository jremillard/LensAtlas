"""Disc objective of two lenses, NA 0.85, 0.5747 mm, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 1
EPD = 0.029  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.143186, -0.239735, -0.409752, -0.277114, -1.67201, 3.37892, -40.5421),
    2: (-490.930053, 0.0188677, 0.0377014, -1.10654, 1.99457, -18.1894, 28.8857),
    3: (-0.024229, 0.152164, 2.50036, -9.16245, 34.8714, 0.000146318, 0.000299313),
    4: (-192.038095, 16.0336, -1130.06, 38491.1, -487143.0, 8.73041e-12, 3.21727e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.65323, 0.471733, 1.494122),  # 1
    (-6.89267, 0.002068, None),
    (0.36152, 0.451734, 1.494122),
    (0.90849, 0.05, None),
    (0.0, 0.1, 1.533),  # 5
    (0.0, 0.0, None),  # 6
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f1"] = focal_length(build(ROWS[0:2], first=1))
out["image_distance"] = None  # this program cannot calculate it
print(json.dumps(out))
