"""Camera lens, 4 elements, 1 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-2.218, 0.41917, 3.2949, -52.974, 204.28),
    4: (-2.0069, 1.3561, -4.9426, -30.184, 459.01),
    8: (-0.5026, -0.033312, -11.781, 38.501, -105.37),
    9: (-1.7306, 1.7265, -17.674, 40.15, -52.184),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-30.3133, 0.3164, 1.84666),  # 1
    (-3.3382, 0.3113, None),
    (-0.5367, 0.3718, 1.4902),
    (-0.6195, 0.3123, None),
    (0.0, 0.1898, None),  # 5
    (-1.137, 0.6327, 1.72916),
    (-0.659, 0.0396, None),
    (0.5626, 0.2215, 1.4902),
    (0.505, 0.68, None),
    (0.0, 0.2, 1.5168),  # 10
    (0.0, 0.006156, None),  # 11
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
