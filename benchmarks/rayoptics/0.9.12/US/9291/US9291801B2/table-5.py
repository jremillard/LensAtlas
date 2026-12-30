"""Wide-angle lens, 5 elements, 2.81 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -0.006122, 0.0001325),
    2: (0.0, 0.01089, 0.001092),
    3: (0.0, 0.03432, -0.003574),
    4: (0.0, 0.01645, -0.008742),
    5: (0.0, -0.006754, 0.0005487),
    6: (0.0, 0.006659, -0.000122),
    8: (0.0, 0.01369, -0.003183),
    9: (0.0, 0.03005, -0.00368),
    10: (0.0, 0.06832, 0.002619),
    11: (0.0, 0.04299, 0.008764),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.246, 0.6, 1.531),  # 1
    (19.624, 0.694, None),
    (92.599, 0.6, 1.531),
    (1.957, 2.227, None),
    (-7.33, 1.212, 1.531),  # 5
    (-2.483, 1.117, None),
    (0.0, 0.328, None),
    (2.502, 1.561, 1.531),
    (-1.902, 0.1, None),
    (-1.585, 0.37, 1.634),  # 10
    (-5.886, 0.7, None),
    (0.0, 0.7, 1.517),
    (0.0, 1.529, None),  # 13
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
