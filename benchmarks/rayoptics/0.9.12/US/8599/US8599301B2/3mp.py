"""Camera lens molded in layers on a glass plate, 4.9 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.0, -0.001746, 0.001419, -0.001244),
    2: (0.0, 0.0, -0.01517, -0.002777, 0.007544),
    3: (0.0, -0.1162, 0.01292, -0.0376, 0.05075),
    4: (0.0, 0.0, -0.04789, -0.002327, -0.006977),
    5: (0.0, 0.0, -0.007803, -0.003196, 0.0009558),
    8: (0.0, 0.0, -0.03542, -0.004762, -0.001991),
    9: (0.0, 0.0, 0.0223, -0.01528, 0.002399),
    10: (0.0, 0.0, -0.0141, 0.001866, 0.000669),
    11: (0.0, 0.0, -0.01908, -0.002251, 0.000475),
    12: (0.0, 0.0, -0.00048, 0.00165, 0.0003881),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.646978, 0.7431315, 1.37),  # 1
    (2.97575, 0.5756877, 1.62),
    (1.855751, 1.06786, 1.37),
    (3.479259, 0.2, 1.62),
    (9.857028, 0.059, None),  # 5
    (0.0, 0.2, 1.52),
    (0.0, 0.23, None),
    (-9.140551, 1.418134, 1.62),
    (-3.892207, 0.2, 1.37),
    (-3.874526, 0.1, 1.62),  # 10
    (3.712696, 1.04, 1.37),
    (-2.743629, 0.4709611, 1.62),  # 12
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
