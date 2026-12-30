"""Wide-angle lens, 4 elements, 0.243 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.012  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -21.7175, -0.52221, 3490.34, -50009.1, 297516.0, -653848.0),
    4: (-1.50748, -10.5975, -3667.42, 122923.0, -1687170.0, 9080100.0, 0.0),
    5: (0.159887, -33.2148, -66.8936, -143281.0, 5573700.0, -66032200.0, 0.0),
    9: (-10.4828, -194.03, 18834.1, -1324190.0, 60256400.0, -1524690000.0, 16076400000.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.4335, 0.052, 1.51),  # 1
    (0.0, 0.1, 1.51633),
    (0.0, 0.01, 1.51),
    (0.089, 0.121, None),
    (0.2059, 0.044, 1.61915),  # 5
    (0.0, 0.2, 1.51633),
    (0.0, 0.12, 1.51633),
    (0.0, 0.159, 1.51),
    (-0.1654, 0.005, None),
    (0.0, 0.358, 1.51633),  # 10
    (0.0, 0.079486, None),  # 11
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
