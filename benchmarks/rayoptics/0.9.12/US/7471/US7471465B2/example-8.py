"""Small fisheye lens, 5 elements, 0.68 mm, f/3.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.034  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0267, 0.008705, -4.528e-05, -2.289e-06),
    4: (-0.3662, 0.009131, -0.00061, 0.0008233),
    6: (-0.4033, -0.001157, -0.004853, -0.007421),
    7: (0.5682, 0.02767, -0.01325, -0.0192),
    10: (-0.4523, 0.03225, -3.031, 17.24),
    11: (-1.7323, 0.09519, 0.2786, 0.05991),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.273, 0.6, 1.5251),  # 1
    (4.427, 2.047, None),
    (-12.964, 0.617, 1.5251),
    (3.758, 0.425, None),
    (-6.87, 0.7, 1.5251),  # 5
    (1.481, 0.394, None),
    (1.568, 2.0, 1.6073),
    (2.791, 0.259, None),
    (0.0, 0.05, None),
    (0.954, 1.976, 1.5251),  # 10
    (-0.892, 0.498, None),
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 13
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
