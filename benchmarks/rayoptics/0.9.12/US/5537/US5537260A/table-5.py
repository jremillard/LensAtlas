"""Catadioptric lithography lens for 248 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 62.7514  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -6.91799e-10, 5.26952e-15, 6.10046e-19, 1.59429e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-136.1154, 16.83, 1.50833),  # 1
    (-152.5295, 4.5206, None),
    (-270.1396, 20.5341, 1.50833),
    (-191.8742, 90.8476, None),
    (-188.9, 17.5, 1.50833),  # 5
    (-284.7476, 2.97, None),
    (433.8174, 25.8293, 1.50833),
    (-841.5599, 149.4549, None),
    (0.0, -61.0, "mirror"),
    (-190.3251, -34.4584, 1.50833),  # 10
    (-8413.4836, -51.5487, None),
    (690.5706, -11.88, 1.50833),
    (-146.4997, -10.6267, None),
    (-265.9886, -24.1851, 1.50833),
    (1773.5314, -1.5, None),  # 15
    (-244.9899, -11.88, 1.50833),
    (-142.8558, -21.6411, None),
    (0.0, -71.28, 1.50833),
    (0.0, 71.28, "mirror"),
    (0.0, 1.98, None),  # 20
    (0.0, 5.94, 1.50833),
    (0.0, 18.5263, None),
    (-306.7531710609, -18.5263, "mirror"),
    (0.0, -5.94, 1.50833),
    (0.0, -1.98, None),  # 25
    (0.0, -71.28, 1.50833),
    (0.0, -60.4, 1.50833),
    (0.0, -1.98, None),
    (0.0, -4.455, 1.50833),
    (0.0, -1.188, None),  # 30
    (-127.4561, -13.0104, 1.50833),
    (-1398.8019, -1.188, None),
    (-98.8795, -12.2874, 1.50833),
    (-424.1302, -1.188, None),
    (-132.0104, -17.8706, 1.50833),  # 35
    (-70.9574, -3.1246, None),
    (-123.1071, -19.9496, 1.50833),
    (-585.4471, -0.198, None),
    (-137.8349, -6.0885, 1.50833),
    (-292.6179, -4.0, None),  # 40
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
