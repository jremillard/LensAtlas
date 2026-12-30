"""Projection lens with plastic aspheres, 53 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.88003, -1.2448, 1.4236, -0.88206, 0.0),
    4: (0.0, 0.81518, -1.2137, 1.0032, -0.73148, 0.0),
    7: (0.0, 0.52058, 0.24897, 0.4964, -1.9342, 2.013),
    8: (0.0, 0.60791, 0.38175, 0.49587, -1.2329, 0.82884),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.271, 0.1239, 1.57135),  # 1
    (0.9877, 0.1727, None),
    (20.4039, 0.1735, 1.491),
    (1.9497, 0.7999, None),
    (4.5264, 0.3167, 1.713),  # 5
    (-1.9081, 2.2517, None),
    (12.1403, 0.1425, 1.491),
    (-6.21, 0.0099, None),
    (1.9305, 0.2979, 1.713),
    (-1.1767, 0.0501, 1.68893),  # 10
    (1.2792, 0.5284, None),
    (2.6613, 0.3341, 1.62041),
    (-1.7543, 0.5404, None),
    (0.0, 1.2147, 1.51633),
    (0.0, 0.0, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
