"""Projection zoom lens, 13 elements, 12.3 to 17.9 mm, f/2.56 to 3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.62  # no value depends on it

POSITIONS = {  # d4, d11, d16, d23, d25
    1: (15.25, 14.79, 1.56, 0.8, 32.045),
    2: (17.33, 7.38, 2.0, 0.94, 36.788),
    3: (16.62, 2.26, 2.37, 1.56, 41.529),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (15.413, 6.8599e-05, -1.6435e-07, 2.2089e-10, 1.2552e-14, -3.9118e-16, 4.4967e-19, -1.6559e-22),
    4: (2.4155, 6.7062e-05, -8.8985e-08, -2.7935e-10, 9.9796e-13, 1.1059e-15, -6.4218e-18, 5.8455e-21),
    24: (16.045, -1.0582e-05, 5.5748e-08, 5.8491e-10, 5.1475e-12, 0.0, 0.0, 0.0),
    25: (-47.321, 2.2807e-06, 5.9153e-08, 3.4806e-10, 3.4453e-12, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d16, d23, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (76.324, 4.0, 1.7432),  # 1
        (40.449, 23.98, None),
        (-135.284, 4.0, 1.53159),
        (54.697, d4, None),
        (41.315, 1.6, 2.0027),  # 5
        (21.192, 5.08, 1.75211),
        (34.918, 15.97, None),
        (-23.248, 2.49, 1.7433),
        (44.087, 1.19, None),
        (78.153, 4.68, 1.84666),  # 10
        (-44.19, d11, None),
        (30.739, 4.15, 1.738),
        (295.716, 7.93, None),
        (18.937, 4.74, 1.52249),
        (-139.1, 0.3, None),  # 15
        (0.0, d16, None),
        (-87.887, 1.6, 1.8061),
        (11.428, 5.35, 1.497),
        (-52.339, 1.9, None),
        (-21.104, 1.6, 1.85026),  # 20
        (-46.94, 0.3, None),
        (39.206, 4.9, 1.497),
        (-21.563, d23, None),
        (-61.821, 1.6, 1.48749),
        (-86.236, d25, None),  # 25
        (0.0, 1.0, 1.5168),
        (0.0, 0.0, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
