"""Camera lens, 6 elements, 7.96 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.002984, -0.00365257, 0.0002397569, -7.167973e-05, 3.974876e-06),
    2: (-0.5097605, -0.0004599566, 0.0005444733, -0.0001625769, 1.319103e-05),
    6: (-1.0921658, 1.621594e-05, 0.001008185, -0.0001258242, 1.483907e-06),
    7: (-0.5855829, 0.002267968, 0.0002679303, 3.484989e-05, -5.803231e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.374, 0.5, 1.64769),  # 1
    (4.1725, 0.30365, None),
    (6.0397, 1.86555, 1.83481),
    (-5.0262, 0.61037, None),
    (0.0, 2.46092, None),  # 5
    (-4.9699, 1.38991, 1.8061),
    (-3.405, 0.59011, None),
    (-4.4015, 0.5, 1.84666),
    (15.7131, 0.216, None),
    (31.958, 3.18347, 1.83481),  # 10
    (-5.3586, 4.62395, None),
    (0.0, 1.78, 1.5168),
    (0.0, -0.04257863, None),  # 13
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
