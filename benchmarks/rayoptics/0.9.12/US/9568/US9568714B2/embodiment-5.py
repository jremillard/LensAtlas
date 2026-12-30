"""Small wide-angle projection lens f/2.8, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.051  # no value depends on it
DISTANCE = 467.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-9.0527, 0.11219, -0.03853, 0.0076289, 5.1083e-05, -0.00047277, 0.00011072, -7.5456e-06),
    2: (-14.7194, 0.35996, -0.20618, 0.26867, -0.15763, -0.0014009, 0.056362, -0.018603),
    6: (-39.3139, 0.0058884, 0.0074942, -0.00011417, 0.0022185, -0.001626, 0.00089247, -0.00015336),
    7: (-2.6316, -0.00897, -0.00060808, 0.0028704, -0.00075844, 0.001635, -0.00068646, 0.00012246),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.4646, 0.514, 1.5351),  # 1
    (11.1734, 0.6292, None),
    (0.0, 1.9948, 1.5168),
    (0.0, 0.0752, None),
    (0.0, 1.2635, None),  # 5
    (4.3484, 1.4499, 1.5351),
    (-2.128, 0.0921, None),
    (-240.4137, 0.5721, 1.6385),
    (-3.4338, 2.493, None),  # 9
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
