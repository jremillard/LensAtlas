"""Wide-angle lens, 4 elements, 20.05 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.2315e-07, -6.9333e-09, 1.0829e-11, -2.9832e-14),
    6: (0.0, 9.6497e-05, 4.0701e-07, -1.6259e-09, -9.5513e-12),
    8: (0.0, 7.9854e-05, -8.2164e-08, 6.2832e-11, 1.5176e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.8109, 12.02, 1.801),  # 1
    (9.5754, 16.964, None),
    (0.0, 0.9, None),
    (12.3405, 4.279, 1.84666),
    (7.3893, 4.388, 1.6516),  # 5
    (-23.2374, 11.898, None),
    (-8.6983, 2.0, 1.497),
    (-13.7022, 7.081548, None),  # 8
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
