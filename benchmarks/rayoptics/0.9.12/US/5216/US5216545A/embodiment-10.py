"""US5216545A/embodiment-10: microscope objective, 3 elements, 4.597 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.9761

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.6297e-05, -0.00015957, 2.1248e-05, -9.3051e-07),
    4: (0.0, -0.0015604, 0.00094403, -0.00031243, 2.8655e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.7008, 3.0, 1.456),  # 1
    (-6.6292, 0.9, 1.84666),
    (-14.6434, 2.2139, None),
    (3.5548, 4.0289, 1.755),
    (-59.7239, 0.7022, None),  # 5
    (0.0, -0.00316, None),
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
