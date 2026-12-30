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
    4: (-0.041853, -2.67591e-06, 6.54582e-09, -4.53012e-10, -7.96081e-12),
    5: (0.025492, 5.60604e-06, 5.41652e-08, -2.96158e-11, -1.32509e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.046, 7.551, 1.816),  # 1
    (93.121, 2.979, 1.84666),
    (39.678, 0.166, None),
    (17.394, 2.626, 1.84666),
    (11.326, 9.936, None),  # 5
    (-8.628, 2.021, 1.84666),
    (-11.045, 0.1, None),
    (-106.856, 2.264, 1.84666),
    (124.633, 5.395, 1.816),
    (-20.757, 26.667, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.131994, None),  # 12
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
