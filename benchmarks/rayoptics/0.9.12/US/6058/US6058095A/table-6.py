"""Disc objective of two lenses, NA 0.87, 1.724 mm, table 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 635.0  # nm
STOP = 1
EPD = 0.086  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.192781, -0.00584096, -0.00154354, -0.000224902, -0.000150574, 4.99346e-05, -1.63557e-05),
    2: (-1884.160827, 0.0020666, -0.000614175, 6.0432e-05, -0.000157033, 6.78618e-05, 4.97349e-05),
    3: (-0.121891, 0.00240825, -0.00204726, 0.014361, -0.029906, 0.00623946, -0.00297252),
    4: (-54.236007, -0.116656, -1.43241, 6.55851, 79.7153, -4.7731e-15, -1.61325e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.90838, 1.567111, 1.494122),  # 1
    (-47.77042, 0.535335, None),
    (1.11174, 1.350462, 1.587007),
    (-13.11538, 0.1, None),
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
