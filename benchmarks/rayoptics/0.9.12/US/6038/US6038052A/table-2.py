"""Document scanner lens with a mirror on the back of its second lens, 22.4 mm, magnification -0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 43.9605  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (11.06499, 3.123, 1.53172),  # 1
    (-50.04128, 0.3793, None),
    (-12.45649, 0.75, 1.64769),
    (-105.641, -0.75, "mirror"),
    (-12.45649, -0.3793, None),  # 5
    (-50.04128, -3.123, 1.53172),
    (11.06499, -37.44111, None),
    (0.0, -0.7, 1.5249),
    (0.0, -1.09, None),  # 9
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
