"""Miniature camera lens, 4 elements, 4.191 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (9.2194, -0.01908, 0.037888, -0.10177, 0.16135, 0.0),
    5: (-0.24383, 0.13388, 0.014159, 0.0098725, 0.02117, 0.0),
    6: (-1.9189, 0.11315, 0.008993, -0.0037643, 0.006112, -0.0032633),
    7: (-0.337, 0.083504, 0.024135, -0.005177, -0.0030505, 0.00139),
    8: (-11.949, -0.022629, -0.0017377, 0.0016471, -0.00033214, -0.00018024),
    9: (-4.4249, -0.042296, 0.0093689, -0.0021952, 0.000215, -1.52e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.425, 1.1, 1.58313),  # 1
    (-9.128, 0.2, None),
    (0.0, 0.2, None),
    (-3.207, 1.2, 1.5304),
    (-1.092, 0.34, None),  # 5
    (-0.726, 0.86, 1.583),
    (-1.524, 0.1, None),
    (2.538, 1.14, 1.5304),
    (2.712, 1.793271, None),  # 9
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
out["bf"] = focus(lens)
print(json.dumps(out))
