"""Wide-angle projection lens with a long back distance, 40.51 mm, F/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 811.3307  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.4354e-06, -7.9148e-11, -1.3743e-13, 8.2937e-17, -1.9166e-20, 1.7419e-24),
    4: (0.0, 1.3853e-06, -3.2699e-10, 3.1083e-14, 9.6594e-18, -3.4114e-21, -1.2423e-24),
    16: (0.0, 1.5628e-06, 4.6105e-10, 2.8789e-13, -2.2082e-16, 3.7941e-20, -6.5996e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-562.9973, 7.0, 1.49354),  # 1
    (69.7026, 29.2336, None),
    (-171.8047, 6.0, 1.49354),
    (-472.6218, 51.1723, None),
    (-179.9509, 2.5, 1.8108),  # 5
    (19.7244, 15.0, 1.81264),
    (202.51, 1.0, None),
    (92.9324, 9.0, 1.57829),
    (-28.801, 2.0, 1.8108),
    (-3595.395, 22.8, None),  # 10
    (0.0, 2.6503, None),
    (241.4227, 15.0, 1.51872),
    (-41.4693, 3.5, 1.81264),
    (-1732.975, 4.015, None),
    (-118.0, 7.0, 1.49354),  # 15
    (-74.5824, 0.2, None),
    (2060.494, 18.954, 1.51872),
    (-63.8123, 0.0, None),
    (-215.5601, 18.1276, 1.51872),
    (-62.7541, 170.0, None),  # 20
    (0.0, 3.5, 1.51872),
    (0.0, 0.0012, None),  # 22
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
print(json.dumps(out))
