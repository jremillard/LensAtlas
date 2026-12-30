"""Blue laser disc lens with a chromatic corrector, 4 elements, 3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 405.0  # nm
STOP = 1  # not given in the patent
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    5: (-0.928355, 0.00737867, 0.000515008, 0.00010907, -9.6147e-05, 7.55098e-05, -3.42032e-05, 9.21692e-06, -1.37595e-06, 8.43459e-08),
    6: (-135.791497, 0.00864934, -0.00203022, 0.000375653, -4.31759e-05, -3.37619e-06, -1.23502e-07, 1.42911e-07, 4.33818e-08, -4.10333e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.56452, 1.0, 1.806295),  # 1
    (5.252096, 3.0, 1.605256),
    (-11.863307, 1.0, 1.775916),
    (10.217745, 10.0, None),
    (2.0123, 1.7, 1.623855),  # 5
    (-18.075156, 1.656, None),
    (0.0, 0.6, 1.621462),
    (0.0, 0.0001892964, None),  # 8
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
out["f_objective"] = focal_length(build(ROWS[4:6], first=5))
out["first_lens"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
