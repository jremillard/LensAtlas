"""US5216545A/embodiment-5: microscope objective, 6 elements, 1.857 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.3426

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.0099651, -0.0012868, 0.00037135, -9.5746e-05),
    3: (0.0, -0.016471, 0.0017368, -0.00017202, 2.9363e-06),
    4: (0.0, -0.01297, 0.00094362, -3.0162e-05, -1.2043e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.5511, 0.82, 1.7725),  # 1
    (5.7858, 2.7769, 1.50137),
    (-5.5745, 1.5989, None),
    (2.5871, 3.31, 1.456),
    (-2.5034, 0.48, 1.74),  # 5
    (12.637, 0.11, None),
    (2.4527, 1.24, 1.883),
    (4.1829, 0.289, None),
    (1.135, 1.09, 1.883),
    (1.3109, 0.1644, None),  # 10
    (0.0, 0.09316, None),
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
