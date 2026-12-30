"""Miniature camera lens, 3 elements, 5.15 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (-16.8678, 0.0, -0.16491, 0.0, 0.0027121, 0.0, 0.0050444, 0.0, 0.0010549),
    4: (-1.8145, 0.0, -0.01948, 0.0, -0.044776, 0.0, 0.0026526, 0.0, 0.0029618),
    5: (-1.3226, -0.064377, 0.043582, -0.08804, -0.0045759, 0.022064, -8.0373e-05, 0.001278, -0.0015703),
    6: (-1.8302, -0.064513, -0.1828, 0.1316, -0.01612, -0.018403, 0.0081821, -0.0010329, -1.814e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.3394, 1.4, 1.6583),  # 1
    (13.5166, 1.1, None),
    (-2.3308, 1.3, 1.50869),
    (-1.023, 0.1, None),
    (27.3563, 0.7, 1.50869),  # 5
    (1.5147, 1.82, None),
    (0.0, 0.8, 1.5168),
    (0.0, 0.002301, None),  # 8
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
