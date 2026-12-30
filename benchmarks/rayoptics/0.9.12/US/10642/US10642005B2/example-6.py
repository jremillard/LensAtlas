"""Wide-angle lens, 4 elements, 1 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.0843833, -0.105006, -0.0026716),
    4: (0.0, -0.315336, -0.110611, -0.023869),
    5: (-2.059, -0.110973, -0.207461, -0.0067923),
    6: (0.0, -0.0147047, -0.038631, 0.000142218),
    9: (0.0, -0.343961, 0.00865281, -0.00303525),
    10: (0.0, -0.0156693, -0.182646, -3.20979e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (34.13, 0.34, 1.5311),  # 1
    (1.355, 0.84, None),
    (8.564, 0.34, 1.5311),
    (0.805, 0.3, None),
    (0.97, 0.71, 1.585),  # 5
    (-1.246, 0.03, None),
    (0.0, 0.06, None),
    (0.0, 0.63, None),
    (2.434, 0.9, 1.5311),
    (-16.677, 0.79, None),  # 10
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
