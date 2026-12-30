"""Wide-angle lens, 9 elements, 5.74 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-62.350889, 0.00096949517, -3.2954332e-05, 1.1950989e-06, 1.1327541e-07),
    6: (7.9874619, -5.2068302e-05, 3.1563654e-05, -3.1738709e-06, 2.7159277e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.7182, 2.1, 1.85026),  # 1
    (3.7838, 1.5112, None),
    (16.1324, 0.8, 1.497),
    (5.1165, 2.4119, None),
    (19.8551, 2.8, 1.902),  # 5
    (-14.203, 0.166, None),
    (-11.797, 3.0, 1.53172),
    (8.032, 0.4998, None),
    (0.0, 0.4, None),
    (8.2024, 3.2, 1.497),  # 10
    (-8.2024, 0.1, None),
    (-1721.5094, 3.7326, 1.497),
    (-4.9157, 0.8, 1.85026),
    (-10.0109, 0.798, None),
    (17.264, 4.012, 1.497),  # 15
    (-6.2223, 2.1999, 1.83481),
    (-11.4804, 0.6025, None),
    (0.0, 0.964, 1.51633),
    (0.0, 8.4274, None),  # 19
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[16:-1])
print(json.dumps(out))
