"""Mirror and lens system that images a line of laser diodes, 0.5x, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.71  # no value depends on it
DISTANCE = 28.52  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.59e-05, -4.506e-08, -1.171e-10, -1.282e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-57.049, -28.52, "mirror"),  # 1
    (0.0, -0.15, 1.516617),
    (0.0, -23.5, None),
    (-25.3, -3.5, 1.484686),
    (-69.283, -18.25, None),  # 5
    (-41.867, -3.0, 1.557486),
    (27.1888, -0.1, None),
    (-8.7852, -10.0, 1.557486),
    (-10.669, -0.72, None),
    (0.0, -3.2, 1.613741),  # 10
    (0.0, 0.274, None),  # 11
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
out["na"] = None  # this program cannot calculate it
print(json.dumps(out))
