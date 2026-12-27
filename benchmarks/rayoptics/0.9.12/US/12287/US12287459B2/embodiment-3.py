"""US12287459B2/embodiment-3: seven-element spherical lens, finite object. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

L1 = (1.755, 52.32)
L2 = L5 = (1.946, 17.94)
L3 = L6 = (1.593, 68.34)
L4 = L7 = (1.835, 42.73)

ROWS = [  # radius (0 is flat), thickness, glass
    (8.524008484, 1.013, L1),
    (2.571020153, 2.362, None),
    (8.978686838, 1.0, L2),
    (6.145629393, 0.219, None),
    (0.0, 0.104, None),
    (-19.61687006, 4.964, L3),
    (-5.319766826, 0.12, None),
    (16.21585425, 3.876, L4),
    (-14.60378116, 1.594, None),
    (11.36053902, 1.0, L5),
    (4.371465224, 0.001, None),
    (4.371465224, 2.846, L6),
    (50.0, 0.05, None),
    (9.627529247, 1.61, L7),
    (36.33531784, 0.242, None),
    (0.0, 0.55, (1.517, 64.17)),
    (0.0, 2.453, None),
]


def build(rows, stop, epd, obj=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = obj
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == stop:
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


# No F-number in the lens table; the pupil does not change any expected value.
out = {"f": focal_length(build(ROWS, 5, 3.1546 / 4, obj=5000.0))}
for number, first in enumerate((0, 2, 5, 7, 9, 11, 13), start=1):  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 1, 0.1))
print(json.dumps(out))
