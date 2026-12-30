"""Camera lens, 6 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.2704, -0.05248, 0.01886, -0.3301, -0.02198, 0.0),
    4: (11.79, 0.1022, -0.789, 3.276, -9.879, 0.0),
    5: (11.89, 0.07063, -1.156, 1.529, -2.281, 2.829),
    8: (7.572, -0.1438, 0.01077, 0.2102, 0.00881, -0.09653),
    9: (0.2284, -0.6024, 0.407, -0.02178, -0.06746, 0.01816),
    12: (-4.684, -0.231, 0.08978, -0.03411, 0.00957, -0.0007596),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.819, 0.248, 1.52),  # 1
    (0.0, 0.35, 1.474),
    (0.0, 0.05, 1.52),
    (2.048, 0.311, None),
    (-1.845, 0.05, 1.52),  # 5
    (0.0, 0.35, 1.474),
    (0.0, 0.25, 1.52),
    (-3.168, 0.144, None),
    (2.202, 0.111, 1.52),
    (0.0, 0.35, 1.474),  # 10
    (0.0, 0.145, 1.55),
    (1.43, 0.311, None),
    (0.0, 0.35, 1.516),
    (0.0, 0.066, None),  # 14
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
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
