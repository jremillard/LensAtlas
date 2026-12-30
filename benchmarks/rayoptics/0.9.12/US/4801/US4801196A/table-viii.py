"""Wide angle projection television lens, 59.9 mm F/1.16, table VIII. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -6.61e-07, 6.142e-10, -6.622e-14, -1.393e-17, -2.43e-21, 1.563e-24),
    2: (0.01, -2.06e-07, 4.789e-10, 7.782e-13, -3.658e-17, -2.609e-19, 1.876e-22),
    3: (-0.1, -3.027e-06, -1.45e-09, 9.528e-13, 9.204e-16, 3.834e-19, -6.338e-22),
    4: (-0.1, -1.253e-06, -1.931e-10, 1.797e-13, 9.855e-16, 2.385e-19, -4.361e-22),
    7: (0.01, 1.513e-06, 1.125e-09, 4.918e-14, 1.133e-16, 3.723e-19, -1.457e-22),
    8: (0.0, 1.17e-06, 3.626e-10, 5.665e-13, 1.747e-16, 5.614e-20, -2.52e-22),
    9: (-1.0, -9.168e-06, 7.186e-09, -2.363e-11, 1.905e-14, 2.074e-18, -9.613e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (127.931, 6.3, 1.491),  # 1
    (57.092, 34.09, None),
    (222.5, 7.6, 1.491),
    (-106.51, 18.447, None),
    (475.181, 19.797, 1.517),  # 5
    (-61.926, 0.26, None),
    (104.647, 11.0, 1.491),
    (-922.486, 39.155, None),
    (-49.326, 2.0, 1.491),
    (0.0, 9.599921, None),  # 10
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
