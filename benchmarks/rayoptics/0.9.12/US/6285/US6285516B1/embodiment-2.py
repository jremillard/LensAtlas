"""Camera lens, 6 elements, 7.95 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0138888, -0.003537228, -9.052967e-05, -1.53497e-05, 1.334824e-07),
    2: (-0.449021, 0.00052239, -6.805936e-05, -3.360619e-05, 2.238202e-06),
    6: (-1.4438793, 0.003399553, 0.0007021907, -7.749326e-05, -2.060855e-06),
    7: (-1.1080309, 0.002861609, 0.0002283381, 4.611875e-05, -7.525463e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.4169, 0.5, 1.64769),  # 1
    (4.0706, 0.41483, None),
    (6.6582, 1.81209, 1.83481),
    (-4.8288, 0.52751, None),
    (0.0, 2.35381, None),  # 5
    (-5.6655, 1.27192, 1.8061),
    (-3.9231, 0.50109, None),
    (-4.8683, 0.5, 1.84666),
    (12.5212, 0.216, None),
    (21.8325, 2.96379, 1.83481),  # 10
    (-5.6529, 4.89364, None),
    (0.0, 1.78, 1.5168),
    (0.0, -0.04244332, None),  # 13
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
print(json.dumps(out))
