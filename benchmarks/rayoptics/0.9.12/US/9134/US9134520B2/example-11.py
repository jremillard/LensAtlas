"""US9134520B2/example-11: microscope objective, 9 elements, 9.962 mm, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.9658

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    9: (0.0, 2.5e-08, -1.32542e-13, 2.23241e-16, 1.44998e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.143, 2.8, 1.51742),  # 1
    (14.581, 3.7, 1.74077),
    (550.436, 15.83, None),
    (1177.04, 1.0, 1.66755),
    (18.485, 5.1, 1.49782),  # 5
    (-30.634, 0.2, None),
    (0.0, 1.5, 1.5168),
    (0.0, 0.2, 1.5276),
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.5569),  # 10
    (0.0, 1.5, 1.5168),
    (0.0, 0.2, None),
    (93.183, 4.5, 1.49782),
    (-18.663, 1.0, 1.64769),
    (-51.899, 0.3, None),  # 15
    (24.083, 3.65, 1.49782),
    (-1362.063, 0.2, None),
    (12.975, 5.46, 1.6516),
    (89.546, 8.8, 1.5927),
    (13.2, 5.561, None),  # 20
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
out["fg1"] = float(build(ROWS[12:20], first=13).fl_obj)
out["fg2"] = float(build(ROWS[3:12], first=4).fl_obj)
out["fg3"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
