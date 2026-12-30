"""Night vision objective, 60 degrees, F/1.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 721.27  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 7.8253e-06, -1.11153e-08, 2.15123e-10, -2.38797e-13),
    5: (0.0, 5.67052e-05, 1.78798e-07, 6.8483e-10, 3.50347e-11),
    10: (0.0, -2.902e-06, -1.79986e-08, 7.54531e-10, -2.98986e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-21.8065, 2.3682, 1.687598),  # 1
    (-20.5702, 0.1, None),
    (27.9826, 2.2703, 1.725042),
    (54.9, 1.3072, 1.715941),
    (74.37654, 1.0171, None),  # 5
    (0.0, 0.9206, None),
    (-41.4933, 1.3, 1.727984),
    (20.8195, 6.3, 1.778378),
    (-25.5478, 0.1, None),
    (118.3377, 8.3371, 1.712596),  # 10
    (-19.6293, 0.1, None),
    (-63.579, 2.1617, 1.72724),
    (16.2292, 6.3956, 1.712596),
    (438.3341, 3.9222, None),
    (-12.5848, 1.3, 1.662425),  # 15
    (-384.9873, 0.6, None),
    (0.0, 4.5, 1.483772),  # 17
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
