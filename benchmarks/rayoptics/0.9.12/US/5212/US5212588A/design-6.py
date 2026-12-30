"""Two-mirror lithography system for 193 nm, 3.3 times smaller, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 2181.511134  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0112195272, -4.3782954e-11, -5.3282998e-17, -2.6252808e-23),
    2: (-0.1066135045, -4.3876219e-12, -4.0585805e-18, -3.6094611e-24),
    3: (-1.0112195272, -4.3782954e-11, -5.3282998e-17, -2.6252808e-23),
    4: (-0.1066135045, -4.3876219e-12, -4.0585805e-18, -3.6094611e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1764.53736, -917.308729, "mirror"),  # 1
    (1780.03913, 917.308729, "mirror"),
    (1764.53736, -917.308729, "mirror"),
    (1780.03913, 1115.459595, "mirror"),  # 4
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = None  # this program cannot calculate it
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
