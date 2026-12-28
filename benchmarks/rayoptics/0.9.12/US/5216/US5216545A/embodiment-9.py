"""US5216545A/embodiment-9: microscope objective, 3 elements, 4.684 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.0892

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.0031647, -3.8485e-05, 3.0599e-05, -1.6115e-06),
    4: (0.0, -0.0035111, 0.00060909, -0.00064876, 8.3669e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.0036, 3.8645, 1.60323),  # 1
    (-3.7621, 0.9, 1.84666),
    (-46.7343, 3.6132, None),
    (2.4784, 2.8388, 1.755),
    (34.8132, 0.7009, None),  # 5
    (0.0, -0.00587, None),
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
