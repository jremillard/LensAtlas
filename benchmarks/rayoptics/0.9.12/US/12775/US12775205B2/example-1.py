"""Ultra-short projection system with three mirrors, 125x, 80 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.072  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.1051849, 2.049492e-06, -4.12751e-10, 2.052322e-13, -5.492764e-17, 8.652296e-21),
    28: (-4.789571, -2.943985e-08, 1.922612e-12, -8.387132e-17, 2.160308e-21, -2.42962e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 25.75, 1.51633),  # 1
    (0.0, 3.306682, None),
    (-528.38781, 6.0, 1.986125),
    (-53.59618, 0.1, None),
    (36.16025, 6.593978, 1.913041),  # 5
    (102.64785, 11.898469, None),
    (360.09349, 2.303687, 1.986125),
    (23.69596, 10.97066, 1.486555),
    (-43.41655, 31.906933, None),
    (39.61222, 7.0, 1.611109),  # 10
    (-110.42307, 14.196605, None),
    (-107.62425, 3.384629, 1.917513),
    (52.74696, 4.002725, None),
    (59.79382, 6.739074, 1.797855),
    (-64.89773, 4.086216, None),  # 15
    (-29.8544, 6.54754, 1.938332),
    (-50.82914, 72.91977, None),
    (275.26448, 8.0, 1.849076),
    (1396.48188, 38.982077, None),
    (-448.48764, 19.0, 1.637611),  # 20
    (-187.55816, 25.392163, None),
    (-64.43464, -25.392163, "mirror"),
    (-187.55816, -19.0, 1.637611),
    (-448.48764, -38.982077, None),
    (1396.48188, 38.982077, "mirror"),  # 25
    (-448.48764, 19.0, 1.637611),
    (-187.55816, 49.210956, None),
    (53.46671, -155.0, "mirror"),  # 28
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["fM1"] = None  # this program cannot calculate it
out["fM2"] = None  # this program cannot calculate it
out["fM3"] = None  # this program cannot calculate it
print(json.dumps(out))
