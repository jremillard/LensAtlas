"""Projection lens, 5 elements, 7.9 mm, f/2.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.0, 0.030065, -0.021308, 0.010388, -0.0010298, -0.00075941, 0.00025798, -2.3945e-05, -2.0983e-06, 3.8468e-07, -2.9431e-08, 8.1667e-08, -2.7393e-08, 2.5079e-09, -1.2707e-30, -1.2679e-33, -3.707e-27, -4.5932e-29, -4.5932e-31),
    2: (-1.0, 0.033509, -0.023026, 0.011119, -0.0011464, -0.00042879, 0.00045694, -0.00022118, -6.4569e-06, 2.008e-05, 1.2501e-06, -1.7752e-06, 1.9987e-07, 5.4854e-29, 1.4228e-32, -6.0386e-25, -4.5932e-27, -4.5932e-29, -4.5932e-31),
    10: (-1.0, 0.00099995, -0.0015633, 0.00060436, -0.0001551, 5.9293e-06, 3.4696e-06, -7.4904e-09, -1.3559e-07, 6.2793e-09, 1.9028e-09, -1.6003e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.0, 0.00032641, -0.000818, 0.00011126, -2.9772e-05, 3.6189e-06, -3.8343e-07, 1.5346e-08, 4.5822e-08, -1.2373e-08, 8.6853e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (675.607, 0.75, 1.8061),  # 1
    (6.876, 6.041, None),
    (0.0, 2.449, None),
    (27.382, 1.707, 1.8),
    (-12.745, 0.5, None),  # 5
    (0.0, 5.833, None),
    (-52.038, 0.75, 1.8467),
    (7.231, 4.51, 1.497),
    (-8.522, 3.122, None),
    (19.968, 3.093, 1.7432),  # 10
    (-136.899, 2.549, None),
    (0.0, 11.5, 1.9037),
    (0.0, 2.1, 1.5168),
    (0.0, 0.0004429439, None),  # 14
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
