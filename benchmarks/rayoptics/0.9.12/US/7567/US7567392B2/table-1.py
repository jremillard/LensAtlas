"""Miniature camera lens, 3 elements, 5.21 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.7703, 0.01364, 0.001633, 0.001275, -0.0003069, 0.0, 0.0, 0.0, 0.0),
    2: (20.9484, -0.0152, -0.009725, 0.004909, -0.007542, 0.0, 0.0, 0.0, 0.0),
    4: (-0.8811, -0.0179, -0.05284, 0.1207, -0.2523, 0.2672, -0.1245, -0.02727, 0.0367),
    5: (0.2491, -0.01891, 0.04271, -0.01483, 0.004421, 0.0, 0.0, 0.0, 0.0),
    6: (-51.7785, -0.009479, 0.004576, -0.0005753, 2.747e-05, 0.0, 0.0, 0.0, 0.0),
    7: (-21.2052, -0.01964, 0.0009486, 6.228e-05, -1.252e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.957, 1.14, 1.583),  # 1
    (5.652, 0.32, None),
    (0.0, 0.78, None),
    (-1.345, 0.8, 1.821),
    (-1.83, 0.12, None),  # 5
    (3.989, 1.56, 1.53),
    (5.039, 1.22, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.38, None),  # 9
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
