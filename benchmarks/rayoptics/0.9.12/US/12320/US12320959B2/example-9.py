"""US12320959B2/example-9: five-element camera lens with conic surfaces. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618
EPD = 2.72 / 4.0  # no F-number is given; only paraxial values are asked

L1 = L4 = L5 = (1.62, 23.5)
L2 = L3 = (1.63, 20.4)

ROWS = [  # radius (0 is flat), thickness, glass, then K
    (0.0, -0.26, None),
    (1.6438, 0.5332, L1, -1.1939),
    (3.917, 0.2445, None, -58.922),
    (-10.3252, 0.22, L2, 94.2597),
    (-20.9459, 0.2287, None, 88.3212),
    (5.0509, 0.468, L3, -22.3665),
    (-11.8626, 0.2724, None, 5.3073),
    (-1.3035, 0.536, L4, 0.0376),
    (-0.7816, 0.1387, None, -2.1663),
    (-469.0, 0.65, L5, -99.0),
    (1.2713, 0.4382, None, -4.5309),
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.1616, None),
]  # fmt: skip


def build(rows):
    """The stop is the first surface."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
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


out = {"f": focal_length(build(ROWS))}
for number in range(1, 6):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2]))
print(json.dumps(out))
