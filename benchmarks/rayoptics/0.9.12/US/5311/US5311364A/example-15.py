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
    6: (0.006308, -8.2925e-06, 4.84237e-08, -2.14399e-09, -5.54669e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.324, 6.929, 1.816),  # 1
    (117.736, 2.121, 1.83304),
    (35.866, 0.1, None),
    (13.848, 2.522, 1.847),
    (10.12, 9.887, None),  # 5
    (-9.37, 2.007, 1.847),
    (-12.324, 0.151, None),
    (-87.574, 2.362, 1.82648),
    (128.763, 5.658, 1.82009),
    (-20.368, 28.25, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.119436, None),  # 12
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
