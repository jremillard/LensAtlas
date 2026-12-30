"""Projection television lens, 5 lenses, F/1.04, f = 86.27 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 814.56  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.0905431, -4.60758e-07, -2.26884e-10, -9.27096e-14, 0.0),
    2: (-0.0654288, -1.54891e-07, -1.74919e-10, 1.70525e-14, 0.0),
    3: (0.0054571, -4.10152e-07, 1.60442e-10, 3.04888e-14, 0.0),
    8: (-0.0189068, 1.15004e-07, 4.73235e-11, -2.00578e-14, 0.0),
    9: (-3.58298, -8.39736e-06, 4.61943e-09, -1.95112e-12, 2.78136e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (73.359, 15.32, 1.49407),  # 1
    (-562.04, 14.01, None),
    (-358.084, 3.47, 1.57096),
    (165.43, 12.05, None),
    (116.271, 25.0, 1.59143),  # 5
    (-109.57, 6.51, None),
    (408.278, 7.0, 1.49407),
    (-713.791, 42.36, None),
    (-30.929, 3.47, 1.49407),
    (-47.243, 6.02, 1.4455),  # 10
    (0.0, 10.3, 1.54212),
    (0.0, 0.0, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
