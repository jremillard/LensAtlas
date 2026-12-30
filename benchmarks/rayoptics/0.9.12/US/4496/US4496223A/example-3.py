"""Camera lens with a long-focus front part, 3 elements, f 1.47 times the rear lens. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.074  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 4.52, -50.7, 0.964, 0.00658, 0.0),
    3: (0.0, -8.65, -59.1, -13.7, -0.116, 0.0),
    6: (0.0, 5.17, 151.0, -90000.0, 8380000.0, -296000000.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.2196, 0.085, 1.4917),  # 1
    (1.6069, 0.1221, None),
    (1.3324, 0.01, 1.592),
    (0.1668, 0.04, None),
    (0.1824, 0.0306, 1.4917),  # 5
    (0.2739, 0.9981278, None),  # 6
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
