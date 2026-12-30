"""Camera lens, 4 elements, 5.2 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-6.1445864, -0.03773895, 0.002167207, -0.0001712381, -3.739809e-06, 1.238883e-07),
    7: (-0.9787771, -0.01629791, -0.0002108944, 0.0001949735, -1.372312e-05, -3.778208e-07),
    8: (-14.401424, -0.005056292, -0.002657496, -0.0006058138, 2.292696e-06, 3.666578e-07),
    9: (-7.0183648, -0.0002321751, -0.003355581, -5.973249e-05, 1.220479e-05, 1.313222e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, None),  # 1
    (0.0, 0.2, None),
    (4.29, 1.5, 1.8061),
    (-3.548, 0.77, 1.80518),
    (19.226, 1.1, None),  # 5
    (-2.503, 1.25, 1.50914),
    (-2.293, 0.2, None),
    (3.547, 1.24, 1.50914),
    (3.85, 0.5, None),
    (0.0, 1.0, 1.5168),  # 10
    (0.0, 0.587, None),  # 11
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
