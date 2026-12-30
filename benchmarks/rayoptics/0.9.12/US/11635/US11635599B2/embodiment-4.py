"""Infrared projection lens, 3 elements, 4.47 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.52977, -0.01254, 0.64475, -0.8268, -5.5242, 27.16, -43.519, 25.245),
    4: (-102.02, 1.0022, -2.1057, -5.0806, 39.904, 63.879, -650.37, 991.55),
    5: (-84.639, -1.801, 2.7348, -1.1584, -595.62, 5231.5, 13012.0, -195670.0),
    6: (-0.73369, -3.6147, 27.387, -41.35, 1024.4, -23871.0, 253280.0, -1163000.0),
    7: (4.1572, 0.041679, -1.5716, -33.595, 437.05, -1964.5, 4310.1, -3800.0),
    8: (-0.67031, -0.14911, -0.11446, -9.4871, 41.914, -39.742, -151.42, 286.99),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.43, None),  # 1
    (0.0, -0.43, None),
    (0.903, 0.721, 1.62),
    (2.08, 0.773, None),
    (1.678, 0.213, 1.62),  # 5
    (0.362, 0.564, None),
    (-1.687, 0.539, 1.62),
    (-0.649, 0.5, None),  # 8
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
