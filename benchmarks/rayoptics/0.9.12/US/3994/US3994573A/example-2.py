"""US3994573A, example 2: mirror lens for photographing an X-ray screen. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-840.3, 27.0, 1.62004),  # 1
    (-313.3, 143.1, None),
    (-180.1, 21.0, 1.51633),
    (-341.0, -21.0, "mirror"),
    (-180.1, -143.1, None),  # 5
    (-313.3, -27.0, 1.62004),
    (-840.3, -10.9, None),
    (-90.0, -20.6, 1.51633),
    (-149.2, -2.6, None),
    (-93.6, -12.0, 1.71736),  # 10
    (-56.0, -36.0, 1.51633),  # 11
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_corrector"] = None  # this program cannot calculate it
out["f_mangin"] = None  # this program cannot calculate it
out["f_flattener"] = None  # this program cannot calculate it
print(json.dumps(out))
