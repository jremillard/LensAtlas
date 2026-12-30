"""Camera lens with a 2x front teleconverter. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A4
    3: (0.0, -2.5e-09, -1e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (98.0, 8.55057, 1.5168),  # 1
    (458.8, 0.0, 10001.0),
    (458.8, 0.2, None),
    (94.92662, 12.51787, 1.497),
    (-218.68467, 0.88109, None),  # 5
    (-222.63964, 2.5, 1.84666),
    (-1693.4065, 40.92394, None),
    (-268.34918, 4.8733, 1.84666),
    (-55.70895, 2.0, 1.7725),
    (51.84267, 5.55324, None),  # 10
    (112.43514, 1.3, 1.84666),
    (46.604, 4.1, 1.788),
    (-1133.2893, 0.1, None),
    (33.85568, 3.15, 1.49782),
    (95.74872, 30.94475, None),  # 15
    (108.3076, 1.2, 1.804),
    (10.00677, 4.3, None),
    (-29.02213, 0.9, 1.72916),
    (21.5697, 1.7, 1.84666),
    (36.04176, 0.7, None),  # 20
    (22.21302, 2.1, 1.84666),
    (133.93904, 2.57196, None),
    (0.0, 0.5, None),
    (19.02855, 3.05, 1.49782),
    (-26.30218, 0.2, None),  # 25
    (14.46962, 4.9, 1.757),
    (43.2842, 0.75, None),
    (-27.13969, 0.9, 1.68893),
    (15.23852, 1.4085, None),
    (28.7363, 0.9, 1.83481),  # 30
    (10.1303, 3.85, 1.51823),
    (-21.21893, 24.45608, None),
    (27.67335, 3.0, 1.804),
    (-78.346, 1.0, 1.84666),
    (103.67959, 5.56357, None),  # 35
    (0.0, 2.76, 1.51633),
    (0.0, 2.47, None),
    (0.0, 0.5, 1.51633),
    (0.0, 1.27448, None),  # 39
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["gamma"] = None  # this program cannot calculate it
print(json.dumps(out))
