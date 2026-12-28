"""US9507169B2/example-5: zoom lens, 18 elements, 28.88 to 290.84 mm, f/3.6 to 6.46. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d24, d27, d31
    1: (28.88, 3.6, 1.0, 28.943, 1.989, 26.738, 12.101),
    2: (90.03, 5.27, 38.036, 6.151, 12.893, 23.633, 27.493),
    3: (290.84, 6.46, 90.871, 1.5, 1.987, 36.915, 59.499),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (8.4076, 1.725e-05, 4.3452e-08, -1.4222e-10, -6.5049e-13, 2.113e-15),
    7: (0.55997, 1.049e-05, 1.0659e-07, 3.8357e-10, 7.8231e-13, -3.8906e-15),
    10: (-1.2378, -1.2308e-05, -9.3912e-09, 1.0081e-09, 1.3103e-12, -2.8781e-14),
    11: (5.2958, -1.6399e-05, -4.8014e-08, 6.4311e-10, 1.6519e-12, -2.5999e-14),
    19: (0.24091, -1.3287e-05, -5.8038e-09, 1.2122e-10, -8.0358e-13, 1.6692e-15),
    24: (-4.5723, 1.2527e-05, 2.8115e-09, -2.0636e-11, 3.9484e-13, -1.0798e-15),
}  # fmt: skip


def rows(d5, d14, d24, d27, d31):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (137.911, 2.0, (1.9037, 31.31)),  # 1
        (92.09, 7.189, (1.497, 81.61)),
        (-384.7, 0.2, None),
        (104.384, 4.918, (1.437, 95.1)),
        (317.161, d5, None),  # 5
        (79.259, 1.0, (1.7725, 49.47)),
        (21.8, 5.826, None),
        (-137.33, 0.8, (1.7725, 49.62)),
        (35.147, 0.3, None),
        (29.572, 3.921, (1.8211, 24.06)),  # 10
        (-391.74, 2.577, None),
        (-22.537, 1.699, (1.8061, 33.27)),
        (-19.595, 0.7, (1.7725, 49.62)),
        (-56.14, d14, None),
        (0.0, 1.5, None),  # 15: stop
        (27.787, 6.785, (1.5673, 42.84)),
        (-26.054, 1.0, (1.9037, 31.31)),
        (-157.64, 2.0, None),
        (37.96, 5.736, (1.4971, 81.56)),
        (-31.301, 1.0, (1.9229, 20.88)),  # 20
        (-37.63, 2.0, None),
        (74.927, 1.0, (1.6584, 50.85)),
        (15.44, 6.41, (1.5533, 71.68)),
        (-105.33, d24, None),
        (152.784, 2.714, (1.8467, 23.78)),  # 25
        (-39.519, 0.6, (1.7495, 35.04)),
        (31.284, d27, None),
        (-28.376, 1.0, (1.9037, 31.31)),
        (-64.047, 0.2, None),
        (121.84, 3.156, (1.8467, 23.78)),  # 30
        (-176.07, d31, None),
        (0.0, 2.0, (1.5168, 64.2)),
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
