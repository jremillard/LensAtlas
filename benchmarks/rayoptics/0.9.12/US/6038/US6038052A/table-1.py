"""Document scanner lens with a flat mirror behind two lenses, 22.4 mm, magnification -0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 43.960521  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (9.600234, 1.561812, 1.80318),  # 1
    (-28.780036, 0.670771, None),
    (-13.466258, 0.520604, 1.64769),
    (13.145601, 0.702812, None),
    (0.0, -0.702812, "mirror"),  # 5
    (13.145601, -0.520604, 1.64769),
    (-13.466258, -0.670771, None),
    (-28.780036, -1.561812, 1.80318),
    (9.600234, -37.492858, None),
    (0.0, -0.7, 1.525),  # 10
    (0.0, -1.09, None),  # 11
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
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["mag"] = magnification(lens)
print(json.dumps(out))
