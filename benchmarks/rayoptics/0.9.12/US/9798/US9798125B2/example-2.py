"""Projection system with a curved mirror, 12 lenses, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.18  # no value depends on it
DISTANCE = 9.5  # of the object

POSITIONS = {  # d17, d19, d23, d25, d26
    1: (18.574, 2.866, 6.346, 117.267, -501.0),
    2: (18.393, 1.5, 7.659, 117.501, -408.653),
    3: (18.82, 4.214, 5.0, 117.019, -665.822),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    16: (-1.0, -9e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (-0.9033, -1.517e-05, 3.5669e-08, -2.308e-10, 0.0, 0.0, 0.0),
    24: (-14.5312, -5.779e-06, 2.6773e-08, -3.5126e-11, 2.1847e-14, -6.3646e-18, 0.0),
    25: (0.0, -2.5184e-05, 3.8089e-08, -5.7101e-11, 6.062e-14, -3.8361e-17, 1.0085e-20),
    26: (-0.9377, 3.6543e-08, 4.4815e-11, -4.9371e-14, 1.6311e-17, -2.6339e-21, 1.6296e-25),
}  # fmt: skip


def rows(d17, d19, d23, d25, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 25.97, 1.51633),  # 1
        (0.0, 0.0, None),
        (39.579, 8.0, 1.618),
        (-43.561, 0.2, None),
        (37.875, 8.0, 1.497),  # 5
        (-25.657, 1.2, 1.90366),
        (-509.72, 0.2, None),
        (36.328, 5.6, 1.48749),
        (-29.124, 1.2, 1.90366),
        (35.096, 0.2, None),  # 10
        (18.856, 4.0, 1.53172),
        (-210.721, 7.15, None),
        (0.0, 0.0, None),
        (20.622, 3.2, 1.84666),
        (246.161, 3.515, None),  # 15
        (-266.178, 1.2, 1.8061),
        (20.008, d17, None),
        (-590.282, 6.0, 1.6398),
        (-41.561, d19, None),
        (59.92, 7.0, 1.57501),  # 20
        (-609.935, 6.012, None),
        (-47.461, 2.0, 1.84666),
        (-259.213, d23, None),
        (-45.688, 2.8, 1.53116),
        (50.945, d25, None),  # 25
        (-59.444, d26, "mirror"),  # 26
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
