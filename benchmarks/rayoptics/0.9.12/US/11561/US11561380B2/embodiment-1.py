"""Fisheye lens for a camera, 0.914 mm, f/2, 215 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.046  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0360936, -0.0059909, 0.000221927, 3.66687e-05, -4.60173e-06),
    4: (-0.466402, 0.0500065, 0.0604932, -0.0350474, 0.0314135, -0.0109696),
    5: (0.0, -0.0353407, 0.0208968, -0.0144401, -0.000706547, 0.00164926),
    6: (0.0, 0.0209869, 0.00319045, -0.0101598, 0.00585313, -0.000448093),
    10: (0.0, 0.0766279, -0.153653, 0.141002, -0.0770197, 0.0191731),
    11: (0.0476358, 0.624629, -0.908358, 0.56871, -0.166042, 0.00329393),
    12: (-1.2063, 0.0228623, -0.032688, 0.0386973, -0.0189499, 0.00411829),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.08, 1.73, 1.876),  # 1
    (2.63, 1.538, None),
    (-17.806, 0.6, 1.546),
    (1.534, 1.147, None),
    (-17.529, 1.58, 1.641),  # 5
    (-1.948, 0.23, None),
    (0.0, 0.06, None),
    (6.89, 1.24, 1.7),
    (-2.42, 0.064, None),
    (-3.775, 0.5, 1.641),  # 10
    (1.329, 1.912, 1.546),
    (-1.962, 0.05, None),
    (0.0, 0.88, None),
    (0.0, 0.7, 1.5168),
    (0.0, 0.07, None),  # 15
    (0.0, 0.001, None),  # 16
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["fL1"] = None  # this program cannot calculate it
out["fL12"] = None  # this program cannot calculate it
print(json.dumps(out))
