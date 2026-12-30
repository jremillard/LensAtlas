"""Camera lens, 11 elements, 12.55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.63  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.4515, -4.6778e-05, -3.461e-07, -2.6741e-09),
    17: (0.0, 2.9864e-05, 8.1338e-09, 1.9789e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (34.7869, 2.0, 1.7725),  # 1
    (16.2237, 7.1717, None),
    (41.7532, 3.5469, 1.80518),
    (103.0721, 0.15, None),
    (25.9065, 2.0, 1.48749),  # 5
    (10.6696, 17.05685, None),
    (95.4643, 4.5445, 1.57501),
    (-10.1692, 2.0, 1.7725),
    (193.6844, 0.1, None),
    (42.5027, 2.6873, 1.80518),  # 10
    (-128.1902, 4.5268, None),
    (0.0, 6.11814, None),
    (-35.0299, 2.0, 1.80518),
    (27.1767, 4.7099, 1.58913),
    (-38.0739, 0.15, None),  # 15
    (47.8802, 4.1653, 1.58913),
    (-36.6897, 0.15, None),
    (-68.0376, 2.0, 1.80518),
    (-172.149, 4.2606, 1.7725),
    (-24.2548, 30.0, None),  # 20
    (0.0, 4.2, 1.51633),
    (0.0, 2.5069, None),  # 22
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[19:-1])
print(json.dumps(out))
