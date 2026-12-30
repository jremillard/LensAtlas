"""Projection lens, 6 elements, 7.6 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.0007079, -3.4524e-05, -2.2329e-05, -8.4515e-06, -2.633e-06, -6.8978e-07, -1.4229e-07, -1.7318e-08, -7.6115e-08, 8.8888e-09, 4.0078e-09, 0.0, 0.0, 0.0, 0.0, 4.2661e-26, 4.2661e-28, 4.2661e-30),
    4: (-1.0, 0.0011337, 0.00042847, 3.5354e-05, -1.4238e-05, -8.9885e-06, -3.1622e-06, -8.7759e-07, -5.2167e-07, -3.3457e-07, 1.7491e-07, 0.0, 0.0, 0.0, 0.0, 4.2661e-24, 4.2661e-26, 4.2661e-28, 4.2661e-30),
    12: (-1.0, -0.00021563, -3.2194e-05, -2.1313e-06, -1.466e-07, -9.9762e-09, -1.4682e-10, 1.9193e-10, 6.0224e-11, 7.7088e-12, -5.7597e-12, -5.3935e-12, 3.1651e-12, -2.2898e-13, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-1.0, -0.00020286, -8.3469e-06, -1.8188e-06, -2.2621e-07, -2.3875e-08, -2.483e-09, -2.5615e-10, -1.6115e-11, 9.3212e-12, 1.1361e-11, 7.15e-12, -3.9671e-12, 5.1507e-13, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.866, 1.0, 1.5163),  # 1
    (5.393, 0.818, None),
    (6.668, 1.0, 1.8061),
    (3.422, 2.504, None),
    (9.852, 5.009, 1.6889),  # 5
    (-9.629, 0.059, None),
    (0.0, 2.2, None),
    (0.0, 2.546, None),
    (-345.401, 1.498, 1.8467),
    (6.905, 5.174, 1.497),  # 10
    (-8.813, 4.381, None),
    (34.603, 3.124, 1.864),
    (-25.189, 2.499, None),
    (0.0, 11.5, 1.9037),
    (0.0, 2.1, 1.5168),  # 15
    (0.0, 0.009900139, None),  # 16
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
