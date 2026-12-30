"""Small fisheye lens, 5 elements, 0.48 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-8.48, 0.006441, -4.867e-06, -2.993e-06, 1.979e-08),
    4: (-3.3533, 0.00714, 0.004873, 0.0002212, -9.288e-05),
    6: (-0.7037, -0.01643, -0.001625, 0.001488, -0.0001353),
    10: (-2.9115, -0.01167, 0.07251, -0.0324, 0.0),
    11: (-2.6448, -0.01934, 0.002737, 0.02761, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.615, 0.8, 1.5251),  # 1
    (9.062, 2.71, None),
    (54.535, 0.6, 1.5251),
    (1.801, 1.65, None),
    (-13.067, 0.7, 1.5251),  # 5
    (1.636, 0.241, None),
    (2.561, 5.14, 1.9068),
    (21.995, 0.147, None),
    (0.0, 0.7, None),
    (1.787, 2.372, 1.5891),  # 10
    (-0.834, 0.5, None),
    (0.0, 0.3, 1.5163),
    (0.0, 0.275, None),  # 13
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
