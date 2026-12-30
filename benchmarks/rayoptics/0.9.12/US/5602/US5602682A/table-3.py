"""Video camera lens with correcting plate, 9 elements, 6.27 mm, f/0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -1.094e-05, 1.2483e-07, -1.9506e-09, 9.7455e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (35.829, 1.49, 1.7725),  # 1
    (14.335, 4.91, None),
    (-112.034, 1.29, 1.51633),
    (21.403, 2.16, None),
    (155.159, 4.49, 1.84666),  # 5
    (-24.296, 0.1, None),
    (13.937, 3.74, 1.84666),
    (8.225, 7.09, None),
    (0.0, 10.43, None),
    (-75.16, 6.36, 1.7725),  # 10
    (-18.342, 0.1, None),
    (52.875, 1.49, 1.84666),
    (12.314, 9.11, 1.7725),
    (-78.843, 0.1, None),
    (14.223, 6.36, 1.6691),  # 15
    (76.838, 1.8, None),
    (-500.0, 4.2, 1.49782),
    (500.0, 3.88, None),
    (0.0, 0.8, 1.49782),
    (0.0, 0.002416958, None),  # 20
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
out["f_plate"] = focal_length(build(ROWS[16:18], first=17))
print(json.dumps(out))
