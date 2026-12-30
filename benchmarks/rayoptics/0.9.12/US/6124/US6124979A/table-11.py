"""Wide projection lens for a liquid crystal television, 21.8 mm, F/1.47, table 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 545.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.922849e-06, 1.1360889e-08, -2.4360416e-11, 1.5231357e-14),
    2: (1.3, 2.959755e-06, 2.8846578e-08, -7.948056e-11, 5.192401e-14),
    18: (0.0, -1.521702e-05, 3.144443e-08, -7.399224e-11, 4.562931e-14),
    19: (0.0, 2.093929e-05, -7.243783e-10, -5.439728e-11, 3.890329e-14),
    20: (0.0, 5.127867e-05, -1.076251e-07, 1.392741e-10, -9.944736e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (62.736, 4.55, 1.49345),  # 1
    (39.0, 9.363, None),
    (75.0, 3.0, 1.51877),
    (25.86, 7.6, None),
    (36.316, 3.0, 1.51877),  # 5
    (20.5, 12.884, None),
    (-94.36, 2.7, 1.51877),
    (313.81, 0.1961, None),
    (42.9, 5.7, 1.8553),
    (-486.55, 2.4, None),  # 10
    (-289.33, 4.9, 1.83945),
    (-41.347, 8.422, None),
    (-25.6, 3.0, 1.8553),
    (31.0, 18.5, 1.69988),
    (-34.9, 10.0, None),  # 15
    (53.219, 17.5, 1.62293),
    (-89.5, 12.553, None),
    (290.0, 5.7, 1.49345),
    (-42.5, 6.8, None),
    (-70.0, 3.3, 1.49345),  # 20
    (250.0, 0.0, 1.44712),
    (0.0, 6.5, 1.44712),
    (0.0, 0.9, 1.51877),
    (0.0, 6.7, 1.44712),
    (0.0, 4.1, 1.46624),  # 25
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
