"""Projection television lens, 9 lenses, f = 224.83 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.697278, -8.95645e-09, 6.3918e-12, 1.31085e-16, 1.41669e-20),
    4: (5.0, 2.85974e-08, 8.45958e-12, -4.81453e-17, 3.63277e-20),
    15: (-4.855806, -3.0176e-07, -1.12892e-11, -1.97328e-16, -5.96707e-20),
    16: (-3.318269, -2.46958e-07, -1.3475e-11, 5.87953e-16, -6.14153e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (182.45451, 27.873801, 1.59149),  # 1
    (593.44481, 2.286111, None),
    (325.04759, 11.658987, 1.49413),
    (629.8184, 28.054937, None),
    (-3737.84804, 7.634789, 1.62421),  # 5
    (161.44717, 36.694293, None),
    (230.27617, 35.0, 1.59149),
    (-719.09399, 2.0, None),
    (-1049.01365, 4.0, 1.62421),
    (389.93816, 5.627485, None),  # 10
    (223.16635, 34.701033, 1.59149),
    (-4875.27084, 15.640048, None),
    (484.63235, 35.0, 1.59149),
    (-406.39555, 79.882204, None),
    (-288.03631, 14.451132, 1.49413),  # 15
    (-287.25613, 36.866788, None),
    (-117.88385, 6.622139, 1.62421),
    (0.0, 15.5925, 1.40186),
    (0.0, 11.0, 1.53968),
    (0.0, 0.0, None),  # 20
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
