"""Telecentric projector lens with prism, 13.6 mm F/3, example 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.68  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -5.5889e-06, -9.7883e-09, 3.6472e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (59.146, 4.0, 1.48749),  # 1
    (26.131, 13.2, None),
    (234.521, 5.0, 1.4927),
    (18.311, 45.0, None),
    (28.986, 3.0, 1.85),  # 5
    (20.434, 1.2, None),
    (0.0, 1.0, None),
    (34.655, 3.5, 1.7552),
    (-179.597, 15.0, None),
    (55.466, 1.9, 1.6815),  # 10
    (31.369, 2.0, None),
    (34.655, 6.0, 1.4931),
    (-34.368, 0.3, None),
    (-92.901, 2.0, 1.6815),
    (30.965, 2.1, None),  # 15
    (31.751, 7.0, 1.4931),
    (-39.828, 0.3, None),
    (756.842, 2.4, 1.6815),
    (27.062, 4.1, None),
    (76.47, 5.0, 1.4931),  # 20
    (-49.975, 0.3, None),
    (37.566, 5.0, 1.4931),
    (-235.184, 8.0, None),
    (0.0, 33.0, 1.5168),
    (0.0, 1.156688, None),  # 25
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
