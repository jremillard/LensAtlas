"""Camera lens, 12 elements, 12.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.61  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.9388, -6.7494e-06, -1.201e-07, -1.1977e-09),
    19: (-6.0521, -1.4568e-05, 7.8521e-08, -3.7664e-10),
    20: (0.0, 2.6936e-05, 6.811e-08, -1.5114e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (25.7587, 2.0, 1.72916),  # 1
    (14.516, 8.0114, None),
    (21.4779, 2.0509, 1.51633),
    (10.7046, 5.9987, None),
    (34.2468, 4.1207, 1.69895),  # 5
    (60.1762, 5.53502, None),
    (41.0046, 2.0, 1.72916),
    (8.8714, 5.8748, 1.64769),
    (90.3027, 1.0, None),
    (-22.7154, 5.0119, 1.69895),  # 10
    (-8.5801, 2.5582, 1.801),
    (-36.0826, 0.8188, None),
    (47.3492, 3.7261, 1.7725),
    (-577.3278, 1.0, None),
    (0.0, 4.509, None),  # 15
    (-51.1868, 1.5, 1.80518),
    (30.58, 4.936, 1.48749),
    (-81.0257, 0.15, None),
    (34.6262, 6.6319, 1.43875),
    (-21.7282, 0.15, None),  # 20
    (-134.0324, 5.7167, 1.51633),
    (-21.3461, 30.0, None),
    (0.0, 4.2, 1.51633),
    (0.0, 2.5037, None),  # 24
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[21:-1])
print(json.dumps(out))
