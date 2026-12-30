"""Wide projection lens for a liquid crystal television, 22.0 mm, F/1.36, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 545.0  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (10.716287, 8.6019281e-06, -5.02455e-09, 2.4379249e-12, -9.5389081e-16),
    2: (1.632086, 8.8180996e-06, -4.6148401e-09, -3.2887316e-13, 3.7371178e-16),
    18: (-199.15547, -1.661542e-05, 1.453855e-08, 5.930611e-12, -1.2316672e-14),
    19: (0.470848, 9.8785667e-06, 1.3767643e-08, -5.7808515e-12, 1.316531e-15),
    20: (1.3577642, 5.1724826e-05, -7.6189598e-08, 7.6165477e-11, -3.9655867e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (147.96, 4.55, 1.49345),  # 1
    (97.03, 13.427, None),
    (70.1, 3.0, 1.51877),
    (25.7, 9.0, None),
    (35.429, 3.0, 1.51877),  # 5
    (20.5, 14.604, None),
    (-73.269, 2.7, 1.51877),
    (500.0, 2.0355, None),
    (43.019, 5.7, 1.8553),
    (-750.0, 1.3161, None),  # 10
    (2500.0, 4.9, 1.83945),
    (-53.05, 9.7245, None),
    (-27.0, 3.0, 1.8553),
    (30.5, 18.0, 1.69988),
    (-38.186, 3.4115, None),  # 15
    (48.256, 17.5, 1.62293),
    (-100.0, 8.9737, None),
    (250.0, 8.7, 1.49345),
    (-39.0, 9.5925, None),
    (-49.0, 3.3, 1.49345),  # 20
    (210.0, 0.0, 1.44712),
    (0.0, 3.24, 1.44712),
    (0.0, 0.9, 1.51877),
    (0.0, 5.5, 1.44712),
    (0.0, 4.1, 1.46624),  # 25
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
