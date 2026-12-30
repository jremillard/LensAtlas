"""Miniature camera lens, 2 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.083  # no value depends on it
DISTANCE = 400.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-4.264, 2.5635, -5.1029, 21.1922, -24.4866),
    3: (2.4026, 1.4113, -16.8679, 212.7956, -590.2169),
    4: (-126.0165, -0.37, -5.5929, 30.2835, -78.7899),
    5: (0.6002, -0.7671, 0.0838, 0.9008, -2.6597),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.04, None),  # 1
    (0.6, 0.39, 1.53),
    (1.19, 0.48, None),
    (2.3, 0.4, 1.58),
    (3.1, 0.06, None),  # 5
    (0.0, 0.21, 1.52),
    (0.0, 0.05, None),
    (0.0, 0.4, 1.52),
    (0.0, 0.08, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
