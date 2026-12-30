"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.002157, -3.48432e-06, 1.83188e-09, -3.67833e-10, -4.08177e-12),
    10: (-0.004193, 1.74326e-07, -4.90269e-10, 3.14068e-12, 2.19955e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.109, 7.054, 1.816),  # 1
    (108.746, 2.183, 1.84666),
    (34.857, 0.401, None),
    (13.185, 2.324, 1.84666),
    (9.837, 10.277, None),  # 5
    (-8.757, 1.915, 1.84666),
    (-11.211, 0.462, None),
    (-85.264, 2.289, 1.84666),
    (180.635, 5.645, 1.816),
    (-20.398, 27.076, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.167233, None),  # 12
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
