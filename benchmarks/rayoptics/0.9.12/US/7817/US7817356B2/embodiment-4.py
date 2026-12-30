"""Miniature camera lens, 4 elements, 4.655 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.726475731, -0.003349243, -0.00665169, -0.049408627, 0.043440464, -0.03699486),
    2: (4.117573695, -0.065460835, -0.02162258, 0.029907053, -0.012697532, -0.00204508),
    3: (0.0, -0.065199919, -0.028933083, 0.045144977, -0.000209306, -0.00182799),
    4: (3.513597764, 0.009316601, -0.020723048, 0.015178551, -0.004300016, 0.002410221),
    5: (0.0, 0.075413187, -0.011847085, 0.032458265, -0.01581561, 0.006365875),
    6: (-0.5838724, 0.094444192, -0.00181416, 0.003914018, 0.006437728, -0.000806788),
    7: (-139.2542174, -0.019783073, -0.008799896, 0.006925534, -0.002187875, 0.00024261),
    8: (-8.268858148, -0.034381048, 0.00658013, -0.001130437, 8.85848e-05, -3.25194e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.533, 0.942, 1.53116),  # 1
    (-3.084, 0.1, None),
    (-5.585, 0.49, 1.607),
    (6.13, 0.785, None),
    (-1.466, 0.641, 1.53116),  # 5
    (-1.079, 0.1, None),
    (6.4, 1.116, 1.53116),
    (1.655, 0.65, None),
    (0.0, 0.35, 1.5168),
    (0.0, 0.725, None),  # 10
    (0.0, 0.001349, None),  # 11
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
