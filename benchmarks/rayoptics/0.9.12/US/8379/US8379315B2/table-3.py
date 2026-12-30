"""Camera lens, 14 elements, 22.76 mm, f/3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (1.0, 5.453286e-05, -1.446562e-06, 1.340401e-08, -4.558549e-11),
    11: (-0.252682, 4.300082e-05, 1.174841e-06, -9.883407e-08, -7.696357e-10),
    17: (-0.168485, -0.0001546457, 2.409356e-06, -4.319453e-08, 0.0),
    18: (-0.234634, 0.0002984024, 2.96702e-07, -2.766867e-08, 0.0),
    24: (0.145844, -7.035462e-05, 2.048205e-06, -2.05324e-08, 0.0),
    25: (-0.912171, -1.587416e-05, 1.665169e-06, -1.645959e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (39.815, 2.0, 1.712),  # 1
    (28.709, 11.16, 1.883),
    (219.763, 6.4, None),
    (-1348.208, 0.5, 1.828),
    (20.528, 4.2, 1.58),  # 5
    (34.213, 4.2, None),
    (30.553, 0.9, 1.923),
    (19.879, 4.12, 1.883),
    (149.576, 11.35, None),
    (199.982, 1.25, 1.805),  # 10
    (6.17, 3.8, None),
    (-27.391, 0.6, 1.883),
    (27.391, 0.78, None),
    (18.959, 2.06, 1.923),
    (-79.126, 1.56, None),  # 15
    (0.0, 0.5, None),
    (8.306, 2.4, 1.74),
    (-23.519, 0.99, None),
    (15.081, 1.6, 1.487),
    (-28.768, 0.5, 1.847),  # 20
    (6.998, 0.942, None),
    (-28.108, 1.55, 1.497),
    (-7.455, 8.1, None),
    (11.079, 1.9, 1.805),
    (20.77, 5.2, None),  # 25
    (0.0, 0.3, 1.517),
    (0.0, 0.3, None),
    (0.0, 0.5, 1.517),
    (0.0, 0.6, None),  # 29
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
