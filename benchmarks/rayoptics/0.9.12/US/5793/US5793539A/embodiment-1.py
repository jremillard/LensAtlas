"""Endoscope objective, 24 elements, 1 mm, f/19.131. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.4239, -3.5843),
    43: (0.0, 0.058421, 1.0833e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1118, 1.769),  # 1
    (0.0, 0.0319, None),
    (2.6462, 0.2077, 1.78472),
    (0.0, 0.0639, 1.58144),
    (0.1917, 0.1278, None),  # 5
    (0.0, 0.4095, 1.8061),
    (0.0, 1.0857, 1.8061),
    (-0.6903, 0.0479, None),
    (1.3246, 0.4792, 1.60311),
    (-0.5042, 0.1597, 1.84666),  # 10
    (-2.2115, 0.4521, None),
    (-0.4345, 0.1597, 1.58144),
    (0.0, 0.3674, 1.60311),
    (-0.6363, 1.1182, None),
    (3.0238, 6.9808, 1.62004),  # 15
    (0.0, 0.4121, None),
    (2.2567, 0.1597, 1.8061),
    (1.031, 0.4792, 1.6516),
    (-4.0382, 0.2875, None),
    (0.0, 6.9808, 1.62004),  # 20
    (-3.0238, 1.278, None),
    (3.0238, 6.9808, 1.62004),
    (0.0, 0.4121, None),
    (2.2567, 0.1597, 1.8061),
    (1.031, 0.4792, 1.6516),  # 25
    (-4.0382, 0.2875, None),
    (0.0, 6.9808, 1.62004),
    (-3.0238, 1.278, None),
    (3.0238, 6.9808, 1.62004),
    (0.0, 0.4121, None),  # 30
    (2.2567, 0.1597, 1.8061),
    (1.031, 0.4792, 1.6516),
    (-4.0382, 0.2875, None),
    (0.0, 6.9808, 1.62004),
    (-2.2567, 3.1214, None),  # 35
    (3.3895, 0.1438, 1.78472),
    (1.3059, 0.4153, 1.66672),
    (-3.0026, 0.5415, None),
    (0.0, 0.4792, 1.7682),
    (0.0, 0.5112, None),  # 40
    (0.0, 1.154, 1.7682),
    (0.0, 0.1597, 1.51633),
    (0.0, 0.0, None),
    (0.0, 1.9968, None),
    (1.5974, 0.6663, 1.816),  # 45
    (6.9371, 0.4275, None),
    (-4.3812, 0.4639, 1.74077),
    (1.0667, 0.5329, None),
    (2.323, 0.5469, 1.67003),
    (-4.1071, 0.7987, None),  # 50
    (0.0, 0.1597, 1.51633),
    (0.0, 2.222333, None),  # 52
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
