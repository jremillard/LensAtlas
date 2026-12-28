"""US5216545A/embodiment-8: microscope objective, 4 elements, 1.907 mm, NA 1.234. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.70648

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00015859, 4.4997e-06, 2.7856e-06, -5.2578e-06),
    4: (0.0, -0.0095618, -0.0014577, 0.00019322, -2.6279e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.726, 2.15, 1.497),  # 1
    (-3.7352, 1.41, 1.74),
    (6.3479, 0.5778, None),
    (2.7576, 1.53, 1.6425),
    (-5.0042, 0.08, None),  # 5
    (1.0496, 1.2759, 1.51633),
    (0.0, 0.2326, None),
    (0.0, 0.01358, None),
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
