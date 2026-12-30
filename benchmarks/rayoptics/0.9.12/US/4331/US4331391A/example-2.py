"""Wide-angle lens, 14 elements, 1 mm, f/4.983. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 0.55853, -33.279, -144.42, 15586.0),
    13: (0.0, 1.63547, 28.942, -42.037, 1715.6),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.4736, 0.1018, 1.6032),  # 1
    (0.6391, 0.0724, None),
    (1.3925, 0.0317, 1.7885),
    (0.3324, 0.1074, None),
    (0.4278, 0.0819, 1.8807),  # 5
    (1.1822, 0.0493, None),
    (2.01, 0.0371, 1.6129),
    (0.1704, 0.0866, 1.5567),
    (1.051, 0.0185, 1.7755),
    (1.8631, 0.0238, 1.7847),  # 10
    (13.622122, 0.0204, None),
    (0.0, 0.0388, None),
    (5.417852, 0.0238, 1.7847),
    (-2.5951, 0.0185, 1.8807),
    (-1.051, 0.0919, 1.5567),  # 15
    (-0.1704, 0.0371, 1.6129),
    (-2.01, 0.0686, None),
    (-1.9008, 0.0819, 1.8807),
    (-0.4844, 0.2172, None),
    (-0.3514, 0.0317, 1.7885),  # 20
    (-1.1862, 0.0034, None),
    (-1.1378, 0.1223, 1.6433),
    (-1.2371, 0.3374, None),  # 23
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
