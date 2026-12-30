"""Camera lens, 3 elements, 26.39 to 49.6 mm, f/6.35 to 11.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (19.9535, 5.379005),
    2: (15.5227, 14.32366),
    3: (10.8598, 32.014048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.794321, -0.000346085, 5.6779e-05, -6.50261e-07, -8.76053e-08),
    2: (-29.88028, 0.000142357, 9.80052e-05, 2.91605e-06, 3.35776e-08),
    3: (-20.0, -0.000673834, -7.00292e-06, 8.82496e-06, -4.54392e-07),
    4: (0.219663, -0.000286855, -6.99632e-06, -8.83949e-07, 7.85818e-09),
    5: (-0.296758, -0.000106986, -2.35967e-06, 6.52256e-08, -4.93713e-10),
    6: (-2064.763, -7.51705e-05, 8.45288e-07, -4.22464e-09, 5.07331e-12),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (-13.6495, 1.10013, 1.734826),  # 1
        (1621.7, 0.79621, None),
        (87.2737, 2.922, 1.492609),
        (-6.04327, d4, None),
        (-13.3418, 1.0, 1.55385),  # 5
        (-1907.72, d6, None),  # 6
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
