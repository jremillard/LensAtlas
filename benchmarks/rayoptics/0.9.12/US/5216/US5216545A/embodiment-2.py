"""US5216545A/embodiment-2: microscope objective, 6 elements, 8.785 mm, NA 0.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.0822

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 0.0091098, 0.0026588, 0.00019679, 0.00018049),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (26.8542, 2.7, 1.60311),  # 1
    (-11.2306, 1.31, 1.7859),
    (-76.6325, 22.1901, None),
    (10.5455, 3.2, 1.497),
    (-10.7448, 1.02, 1.80518),  # 5
    (-22.4407, 0.1, None),
    (4.7134, 2.32, 1.883),
    (-36.6795, 3.0209, 1.80518),
    (2.7369, 1.0, None),
    (0.0, -0.32747, None),  # 10
]


def build(rows, distance=1e10, first=1):  # first: number in the lens
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
        if first + number - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + number - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
print(json.dumps(out))
