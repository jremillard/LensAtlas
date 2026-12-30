"""Blu-ray type disc lens with corrector, 3 elements, NA 0.85, 410 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 410.0  # nm
STOP = 5
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-6.092373, 0.00164522, 0.00165341, 0.00237202, -0.000831718, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.107492, 0.000113991, 7.56886e-05, 9.61254e-07, 4.53347e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.4868, 0.0036861, -0.000131835, 0.00188556, -0.00309584, 0.00219847, -0.000588395, -8.40131e-05, 4.34856e-05, -1.46533e-06),
    7: (0.0, 0.103679, -0.190848, -0.0926785, 0.287996, 0.195929, -0.393015, -0.000208769, 0.0568055, -0.00011778),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.43233, 1.0, 1.52957),  # 1
    (4.96737, 3.98, None),
    (-37.75778, 1.0, 1.52957),
    (-5.07138, 5.0, None),
    (0.0, 0.0, None),  # 5
    (1.4792, 2.3, 1.852),
    (28.0979, 0.44, None),
    (0.0, 0.1, 1.62),  # 8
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
out["objective"] = focal_length(build(ROWS[5:7], first=6))
print(json.dumps(out))
