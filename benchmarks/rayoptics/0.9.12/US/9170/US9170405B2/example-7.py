"""Camera lens, 6 elements, 27.528 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    7: (0.0, 0.00343159624, -0.0043301607, 0.00100695747, 0.000712287743, -0.000671643625, 0.00019776854, -2.20744279e-05, 1.57514841e-07),
    8: (0.0, 0.00201761949, -0.00115851947, -0.000178716067, 0.000327636597, -9.25782074e-05, -1.15243055e-07, 3.48341041e-06, -4.01597833e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (27.375, 0.76, 1.761821),  # 1
    (14.7943, 2.1, 1.882997),
    (-27.7403, 0.2, None),
    (-23.1648, 1.0, 1.690893),
    (68.6073, 1.67, None),  # 5
    (0.0, 4.0, None),
    (-7.6231, 3.3, 1.6779),
    (-6.0071, 4.57, None),
    (-9.0209, 0.85, 1.805181),
    (-21.2163, 3.63, None),  # 10
    (30.1303, 3.7, 1.882997),
    (97.8046, 1.67, None),
    (0.0, 2.8, 1.55),
    (0.0, 7.398339, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
