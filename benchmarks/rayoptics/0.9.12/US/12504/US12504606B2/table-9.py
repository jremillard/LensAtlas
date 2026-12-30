"""Telephoto lens, 5 elements, 40 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.30772, 0.0002434049, 7.214033e-06, 5.593573e-07, -4.392295e-08, 2.605285e-09, -6.401144e-11),
    2: (0.0, 0.0005458166, 4.124386e-06, -8.694089e-07, 4.095448e-08, -1.287414e-09, 0.0),
    5: (2.01496, -0.0002825252, 1.76671e-05, -1.080132e-05, 7.913877e-07, -4.074319e-08, 0.0),
    7: (-3.88239, -0.0007946509, -2.850065e-05, 1.211878e-05, -4.177154e-07, -7.901091e-08, 8.393959e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.255, 2.3, 1.58913),  # 1
    (-22.62, 0.05, None),
    (-46.064, 0.7, 1.75519),
    (10.944, 2.163, None),
    (13.193, 2.121, 1.65037),  # 5
    (-7.921, 0.05, None),
    (-9.513, 0.517, 1.63492),
    (15.03, 0.632, None),
    (70.792, 0.8, 1.5441),
    (9.69, 23.0, None),  # 10
    (0.0, 0.11, 1.5168),
    (0.0, 0.424, None),  # 12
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
