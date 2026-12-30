"""Miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (8.1966, -0.031174, 0.062154, -0.036541, 0.016101),
    5: (-57.0316, 0.05598, -0.046238, 0.012293, 0.0),
    6: (0.0, 0.091922, -0.050945, 0.0096274, 0.0),
    7: (-0.3738, 0.025736, 0.0035168, -0.00056535, 0.0003378),
    8: (-3.0464, -0.031383, -0.0010264, 0.0014742, -0.00012517),
    9: (-2.1898, -0.045943, 0.0084927, -0.0010401, 6.3153e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (2.7742, 0.8625, 1.60311),
    (-17.906, 0.3632, None),
    (-3.9643, 0.6, 1.57268),
    (4.2871, 0.2022, None),  # 5
    (22.7387, 1.0168, 1.50913),
    (-2.9109, 0.2, None),
    (1.8904, 1.0, 1.50913),
    (1.5825, 1.5109, None),
    (0.0, 0.5, 1.51633),  # 10
    (0.0, 0.2, None),  # 11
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
