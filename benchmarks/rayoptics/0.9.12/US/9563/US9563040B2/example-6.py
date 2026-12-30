"""Endoscope objective, 7 elements, 0.588 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.03  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.0488513, -0.0232544, 0.00396655, 0.000134335),
    6: (0.0, 0.00210465, -0.00518526, 0.000848642, -6.04811e-05),
    16: (0.0, 0.0428587, 0.0308236, -0.0279936, 0.00868532),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.416667, 1.7682),  # 1
    (1.12833, 0.716667, None),
    (-3.66667, 0.458333, 1.9343),
    (-3.13864, 0.083333, None),
    (-6.14499, 1.5, 1.5163),  # 5
    (2.88252, 1.143789, None),
    (0.0, 0.666667, 1.5163),
    (0.0, 0.05, None),
    (0.0, 0.166667, None),
    (10.5, 1.133333, 1.816),  # 10
    (-6.47879, 0.166667, None),
    (3.75, 1.681428, 1.816),
    (-3.22553, 0.416667, 1.9343),
    (22.71414, 0.166667, None),
    (3.33333, 1.35, 1.5163),  # 15
    (-3.14155, 0.583333, None),
    (0.0, 0.833333, 1.5163),
    (0.0, 0.833333, 1.5163),
    (0.0, 0.0, None),  # 19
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
