"""Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -1.8641e-05, 8.6364e-08, -4.3924e-10, 1.05e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (33.129, 1.5, 1.7725),  # 1
    (14.011, 5.65, None),
    (-62.988, 1.3, 1.56873),
    (33.22, 1.37, None),
    (149.53, 4.34, 1.84666),  # 5
    (-24.658, 0.1, None),
    (13.545, 4.7, 1.84666),
    (7.461, 16.95, None),
    (-50.944, 6.14, 1.7432),
    (-15.982, 0.1, None),  # 10
    (62.553, 1.5, 1.84666),
    (12.817, 9.03, 1.7725),
    (-58.213, 0.1, None),
    (14.475, 7.17, 1.6516),
    (108.754, 4.55, None),  # 15
    (0.0, 6.0, 1.49782),
    (0.0, 0.003476189, None),  # 17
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
