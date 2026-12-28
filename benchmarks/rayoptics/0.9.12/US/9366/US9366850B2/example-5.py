"""US9366850B2/example-5: microscope objective, 15 elements, 2 mm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.4

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    12: (-1.0, 6.66667e-08, -8.55266e-12, 7.1325e-14, -8.32008e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.255, 0.7, 1.6935),  # 1
    (2.816, 1.8, 1.84666),
    (-8.297, 1.0, 1.8044),
    (8.906, 1.0, None),
    (0.0, 4.2, None),  # 5
    (-6.922, 1.0, 1.64769),
    (19.133, 3.5, 1.43425),
    (-4.721, 1.3, 1.6935),
    (-7.371, 0.2, None),
    (0.0, 3.0, 1.5168),  # 10
    (0.0, 0.06, 1.5569),
    (0.0, 0.0, 10001.0),
    (0.0, 0.06, 1.5276),
    (0.0, 2.5, 1.5168),
    (0.0, 1.2, None),  # 15
    (-35.407, 1.0, 1.72342),
    (45.081, 3.8, 1.49782),
    (-18.233, 0.2, None),
    (618.196, 1.2, 1.72342),
    (18.566, 5.3, 1.603),  # 20
    (-38.948, 0.1, None),
    (35.04, 5.0, 1.49782),
    (-26.659, 1.2, 1.6134),
    (46.563, 5.0, 1.49782),
    (-30.812, 0.1, None),  # 25
    (22.632, 3.8, 1.5924),
    (500.0, 0.1, None),
    (11.479, 3.2, 1.72916),
    (19.0, 12.18, None),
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
out["fg1"] = float(build(ROWS[9:29], first=10).fl_obj)
out["fg2"] = float(build(ROWS[0:9]).fl_obj)
print(json.dumps(out))
