"""Camera lens, 4 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.2342, 6.0209, -6.399, 31.361, 374.18),
    4: (-1.5498, 2.6051, 5.361, -152.79, 435.03),
    8: (-3.914, 3.1002, -19.749, 22.207, 79.025),
    9: (-3.0074, 4.3944, -26.639, 26.483, 235.46),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1724, 0.2145, 1.84666),  # 1
    (1.5727, 0.2566, None),
    (-0.4309, 0.2418, 1.50848),
    (-0.5138, 0.2756, None),
    (0.0, 0.1627, None),  # 5
    (-1.9621, 0.6759, 1.62299),
    (-0.6005, 0.0286, None),
    (0.5114, 0.1716, 1.50848),
    (0.4588, 0.589, None),
    (0.0, 0.186, 1.5168),  # 10
    (0.0, -0.000783, None),  # 11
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
