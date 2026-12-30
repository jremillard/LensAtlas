"""Wide-angle wafer lens, 1.31 mm f/3.2, 91 degrees, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.066  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.9867, -0.0168, -0.0786, 0.163, -0.1001, 0.0),
    4: (-0.2828, -0.0594, 0.421, -1.1849, 6.426, 0.0),
    9: (0.0, 0.8856, -3.443, 84.7944, -357.5598, 0.0),
    10: (-11.0167, -0.1289, -0.4469, 0.2443, -0.9895, 0.0091),
    14: (9.1209, 0.3333, -0.9361, 0.8047, -0.4406, 0.0602),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3, 1.517),  # 1
    (0.0, 0.02, 1.511),
    (1.102, 0.94, None),
    (0.596, 0.229, 1.52),
    (0.0, 0.0, None),  # 5
    (0.0, 0.3, 1.517),
    (0.0, 0.0, None),
    (0.0, 0.12, 1.595),
    (3.165, 0.581, None),
    (1.867, 0.066, 1.511),  # 10
    (0.0, 0.0, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.129, 1.511),
    (8.882, 0.363, None),
    (0.0, 0.4, 1.517),  # 15
    (0.0, 0.04, None),  # 16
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
