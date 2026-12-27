"""US12591111B2/example-3: nine-element miniature camera lens with conic surfaces. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

A = (1.546, 56.0)
B = (1.677, 19.2)
C = (1.667, 20.4)
D = (1.57, 37.4)
FILTER = (1.518, 64.2)

ROWS = [  # radius (0 is flat), thickness, glass, then K
    (2.738, 0.906, A),
    (12.118, 0.067, None),
    (11.796, 0.293, A),
    (15.276, 0.062, None),
    (9.511, 0.242, B),
    (4.756, 0.466, None),
    (-80.0, 0.318, A, -94.9333),
    (-82.565, 0.272, None, 94.9207),
    (33.797, 0.377, C, 25.1367),
    (16.284, 0.584, None, -10.4559),
    (9.85, 0.495, D, -28.0517),
    (13.607, 0.541, None, -90.426),
    (3.649, 0.429, A, -4.484),
    (15.376, 0.091, None, -4.484),
    (17.0, 0.401, D, -43.8087),
    (16.398, 0.764, None, 11.8383),
    (6.093, 0.493, A, -84.4472),
    (2.024, 0.37, None, -7.0202),
    (0.0, 0.11, FILTER),
    (0.0, 0.8, None),
]


def build(rows, epd):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, *conic) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 1:
            sm.set_stop()
        if conic:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=conic[0])
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


out = {"f": focal_length(build(ROWS, 6.85 / 4.0))}
for number in range(1, 10):
    first = 2 * number - 2  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 0.1))
print(json.dumps(out))
