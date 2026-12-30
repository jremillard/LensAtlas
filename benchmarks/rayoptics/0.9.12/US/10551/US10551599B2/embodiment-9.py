"""Camera lens, 15 elements, 24.56 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -5.5766e-06, -9.40593e-09, 5.84881e-12, -3.17028e-14),
    23: (0.0, -1.09975e-05, -1.48146e-09, -9.36205e-12, -5.31145e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (61.88, 2.99, 1.83481),  # 1
    (27.026, 8.34, None),
    (71.747, 3.0, 1.58313),
    (25.706, 6.93, None),
    (92.706, 4.95, 1.883),  # 5
    (-127.713, 0.7, None),
    (-97.467, 2.5, 1.497),
    (39.023, 5.83, 1.83481),
    (-1070.546, 3.79, None),
    (46.333, 5.98, 1.83481),  # 10
    (-47.248, 1.9, 1.54814),
    (21.482, 5.07, None),
    (-53.687, 1.4, 1.65412),
    (197.561, 0.15, None),
    (29.239, 6.73, 1.43387),  # 15
    (-44.333, 2.59, None),
    (0.0, 7.21, None),
    (-17.904, 3.78, 1.60311),
    (-15.383, 2.15, 1.80518),
    (-48.206, 0.25, None),  # 20
    (97.922, 8.54, 1.618),
    (-29.308, 0.25, None),
    (-162.434, 5.28, 1.804),
    (-36.488, 0.2, None),
    (45.104, 2.0, 1.91082),  # 25
    (29.184, 4.64, 1.5927),
    (51.116, 32.73, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
