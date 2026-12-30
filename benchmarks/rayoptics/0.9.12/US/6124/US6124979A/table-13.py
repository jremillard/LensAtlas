"""Wide projection lens for a liquid crystal television, 21.9 mm, F/1.5, table 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 545.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.6575909, 4.1854855e-06, 1.3889917e-08, -2.6624258e-11, 1.5851795e-14),
    2: (1.25, -1.8068249e-06, 3.2344776e-08, -8.1783483e-11, 5.098478e-14),
    18: (-174.7652, -1.276181e-05, 2.8453741e-08, -6.6053801e-11, 4.03735e-14),
    19: (0.3875325, 1.9202213e-05, 5.6344049e-09, -5.5729268e-11, 3.864189e-14),
    20: (3.5862026, 4.6143614e-05, -9.1098741e-08, 1.1338692e-10, -8.2068196e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (66.415, 4.55, 1.49345),  # 1
    (38.0, 11.14, None),
    (75.0, 3.0, 1.51877),
    (25.84, 6.15, None),
    (36.21, 3.0, 1.51877),  # 5
    (20.5, 11.51, None),
    (-88.188, 2.7, 1.51877),
    (3000.0, 0.16, None),
    (42.91, 5.7, 1.8553),
    (-483.0, 3.3, None),  # 10
    (-284.78, 3.5, 1.83945),
    (-40.35, 8.42, None),
    (-25.614, 3.0, 1.8553),
    (31.07, 18.5, 1.69988),
    (-34.944, 10.0, None),  # 15
    (52.48, 18.0, 1.62293),
    (-95.0, 10.8, None),
    (234.02, 5.7, 1.49345),
    (-41.086, 6.86, None),
    (-70.0, 3.3, 1.49345),  # 20
    (500.0, 0.0, 1.44712),
    (0.0, 6.5, 1.44712),
    (0.0, 1.6, 1.51877),
    (0.0, 6.0, 1.44712),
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
