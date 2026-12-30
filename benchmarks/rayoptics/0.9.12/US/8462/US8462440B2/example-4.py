"""Wide-angle lens, 14 elements, 1 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-0.691642, -0.0464563, -0.0607658, 0.00797044, -0.0622218),
    24: (3.01727, -0.025557, 0.00740902, -0.00158247, -0.0777952),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.589, 0.14, 1.59282),  # 1
    (1.836, 0.63, None),
    (2.053, 0.14, 1.497),
    (1.444, 0.85, None),
    (2.497, 0.14, 1.43875),  # 5
    (0.705, 0.92, None),
    (-13.566, 0.35, 1.92286),
    (3.318, 0.28, None),
    (4.072, 0.35, 1.91082),
    (-19.119, 0.07, None),  # 10
    (2.58, 0.14, 1.801),
    (0.919, 0.44, 1.72047),
    (-3.91, 0.05, None),
    (-2.255, 0.35, 1.618),
    (0.748, 0.36, 1.65412),  # 15
    (-3.186, 0.55, None),
    (3.859, 0.17, 1.834),
    (1.185, 0.01, None),
    (1.206, 0.34, 1.497),
    (-0.617, 0.14, 1.834),  # 20
    (-66.074, 0.01, None),
    (5.536, 0.36, 1.497),
    (-0.885, 0.01, None),
    (-2.103, 0.19, 1.71736),
    (-1.534, 2.84, None),  # 25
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
