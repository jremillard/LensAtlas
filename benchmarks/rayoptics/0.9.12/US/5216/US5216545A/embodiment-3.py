"""US5216545A/embodiment-3: microscope objective, 6 elements, 8.574 mm, NA 0.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.88808

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00030437, -1.5628e-06, 1.2259e-08, -6.9258e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.7538, 2.7, 1.58313),  # 1
    (-11.7704, 1.31, 1.816),
    (46.9324, 20.5708, None),
    (99.7867, 3.2, 1.497),
    (-7.6574, 1.02, 1.7847),  # 5
    (-9.3436, 0.1, None),
    (5.8202, 2.32, 1.816),
    (-62.0406, 4.6183, 1.7847),
    (3.3829, 1.895, None),
    (0.0, -0.31693, None),  # 10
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
