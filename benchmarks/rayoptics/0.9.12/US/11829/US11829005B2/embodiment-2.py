"""Wide-angle lens, 8 elements, 2.757 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.461678, -0.001973816, -0.001092328, 0.0001300557, -5.286833e-06, 2.903912e-20),
    4: (-0.76878, 0.003904268, -0.002233602, 0.0002748518, -1.757353e-05, 3.147059e-22),
    9: (6.197226, 0.004309783, 0.0007059398, 0.0001057363, -8.207393e-06, -3.81563e-22),
    10: (-47.876973, -0.005137853, 0.003275222, -0.0004620961, 9.393574e-05, -1.182229e-21),
    14: (-0.73631, -0.002797389, 0.0001474756, -7.219679e-06, -1.748435e-07, 5.586896e-20),
    15: (1.668835, 0.002458659, -6.260831e-05, -1.485496e-06, -2.451171e-07, 2.566115e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.698062, 0.6, 1.713),  # 1
    (3.149247, 1.805832, None),
    (4.729328, 0.5, 1.808),
    (2.12346, 1.511239, None),
    (29.4562, 1.39503, 1.911),  # 5
    (-4.267443, 0.5, 1.607),
    (-14.060062, 0.8, None),
    (0.0, 0.6, None),
    (9.095274, 1.311782, 1.774),
    (-8.748841, 0.1, None),  # 10
    (17.619924, 1.758061, 1.593),
    (-3.03321, 0.5, 1.785),
    (13.527142, 0.989673, None),
    (4.848865, 2.128383, 1.497),
    (-13.188461, 0.3, None),  # 15
    (0.0, 0.5, 1.517),
    (0.0, 2.699818, None),  # 17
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
