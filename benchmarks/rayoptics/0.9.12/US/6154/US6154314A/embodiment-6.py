"""Zoom viewfinder, angular magnification 0.5 to 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (5.0306, 0.595),
    2: (2.6881, 3.098),
    3: (1.5559, 5.2928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.0081, -0.00088949, -1.756e-05, 8.427e-07, 3.0843e-08),
    4: (0.0206, 0.00090246, -2.4544e-05, 1.9954e-06, 1.1109e-08),
    5: (-0.003, -3.8983e-05, -0.00015155, 3.1156e-05, -1.8414e-06),
    6: (0.1229, 0.00040291, -0.0001848, 4.6486e-05, -2.8042e-06),
    12: (-2.0399, -4.3814e-05, -1.282e-06, 8.9292e-08, -1.7535e-09),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-7.7327, 1.0, 1.58423),  # 1
        (12.977, d2, None),
        (6.0114, 3.3714, 1.52542),
        (-7.1354, d4, None),
        (18.6067, 1.1307, 1.58423),  # 5
        (13.2363, 1.0195, None),
        (0.0, 12.0, 1.52542),
        (0.0, 2.1309, None),
        (0.0, -0.1, None),
        (8.9743, 20.4021, 1.52542),  # 10
        (0.0, 1.2184, None),
        (14.0632, 2.7568, 1.49241),
        (-15.8663, 15.92, None),
        (0.0, 0.0, None),  # 14
    ]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
out["fr"] = focal_length(build(table[11:13], first=12))
out["gamma_1"] = None  # this program cannot calculate it
out["gamma_2"] = None  # this program cannot calculate it
out["gamma_3"] = None  # this program cannot calculate it
print(json.dumps(out))
