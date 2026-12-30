"""Telecentric projector lens with prism, 14 mm F/3, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, 2.7414e-06, -1.4397e-08, -3.4547e-11),
    8: (0.0, 1.6008e-06, 7.8596e-08, -7.2404e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (66.288, 3.5, 1.48749),  # 1
    (22.848, 8.0, None),
    (35.813, 4.5, 1.493),
    (15.722, 37.0, None),
    (22.037, 2.5, 1.834),  # 5
    (15.205, 2.2, None),
    (0.0, 0.0, None),
    (20.985, 2.5, 1.80358),
    (630.14, 11.5, None),
    (-43.196, 2.2, 1.7552),  # 10
    (19.887, 9.0, 1.618),
    (-26.241, 0.3, None),
    (145.159, 2.0, 1.6815),
    (30.38, 4.3, None),
    (106.267, 6.4, 1.4931),  # 15
    (-40.27, 0.3, None),
    (32.827, 9.5, 1.4931),
    (-72.527, 9.0, None),
    (0.0, 27.0, 1.5168),
    (0.0, 0.923143, None),  # 20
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
