"""Camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2768, -0.03937, -0.2964, 1.478, -3.81, -4.172, 25.98, -25.03, 9.604, 2.944),
    4: (20.43, 0.02874, -0.4788, 3.302, -14.1, 3.198, 54.92, 13.66, -30.19, -327.1),
    5: (-93.87, -0.5688, 0.9324, -5.773, 5.954, 11.31, -59.86, -29.47, -79.38, -239.5),
    8: (20.8, 0.1618, 0.05781, -0.06961, -0.03632, 0.02855, 0.01611, -0.007643, -0.01873, 0.05595),
    11: (-1000.0, 0.1294, -0.1376, 0.04805, 0.007376, -0.008223, -0.001401, 0.001201, 0.0002209, -0.0001167),
    12: (-10.25, 0.08523, -0.0179, 0.0007431, -3.752e-05, 0.0003178, -5.945e-05, 0.0, 0.0, 0.0),
    15: (-1000.0, 0.2224, -0.3203, 0.1521, -0.01798, -0.005086, 0.0004892, 0.0002648, 3.593e-05, -1.856e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.923, 0.33, 1.507),  # 1
    (0.0, 0.3, 1.53),
    (0.0, 0.08, 1.574),
    (5.0, 0.336, None),
    (-3.144, 0.075, 1.574),  # 5
    (0.0, 0.359, 1.53),
    (0.0, 0.1, 1.574),
    (-4.805, 0.05, None),
    (0.0, 0.678, 1.53),
    (0.0, 0.132, 1.574),  # 10
    (-277.22, 0.2, None),
    (-1.681, 0.05, 1.574),
    (0.0, 0.3, 1.53),
    (0.0, 0.1, 1.574),
    (15.376, 0.108, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
