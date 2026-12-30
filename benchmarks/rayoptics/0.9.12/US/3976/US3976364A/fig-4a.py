"""Block of plastic with lenses made of air, 0.73 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.036  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.094874, 0.125, 1.491),  # 1
    (-10.990797, 0.06, None),
    (1.390682, 0.5, 1.491),
    (1.82348, 0.06, None),
    (0.707941, 0.5, 1.491),  # 5
    (0.68275, 0.06, None),
    (0.25, 0.417673, 1.491),  # 7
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
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["lsa_0.1"] = None  # this program cannot calculate it
out["lsa_0.2"] = None  # this program cannot calculate it
out["lsa_0.3"] = None  # this program cannot calculate it
out["lsa_0.4"] = None  # this program cannot calculate it
print(json.dumps(out))
