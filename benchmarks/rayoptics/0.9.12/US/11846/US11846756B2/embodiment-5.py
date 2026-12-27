"""US11846756B2/embodiment-5: six-element camera lens with conic surfaces. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number), K
    (0.0, 0.04, None, None),  # 1: stop
    (1.9326, 0.495, (1.55, 51.1), -0.6309),
    (-120.0, 0.0723, None, 99.0),
    (-20.5603, 0.3794, (1.55, 55.5), -61.307),
    (-7.2664, 0.03, None, -13.8306),
    (10.8835, 0.25, (1.66, 20.4), 95.1124),
    (3.17, 0.2907, None, 5.83),
    (20.1885, 0.4285, (1.61, 28.4), -44.1994),
    (6.4794, 0.3024, None, 12.144),
    (2.3184, 0.5359, (1.56, 42.7), -12.4999),
    (-3.7098, 0.4174, None, -16.8121),
    (-5.6196, 0.3138, (1.54, 56.1), 3.5215),
    (1.6791, 0.1579, None, -10.4313),
    (0.0, 0.11, (1.52, 64.2), None),
    (0.0, 0.6, None, None),
]


def build(rows, epd):
    """The stop is the first surface of rows."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass, conic) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 1:
            sm.set_stop()
        if conic is not None:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=conic)
    opm.update_model()
    return opm


def focal_length(opm):
    return opm["analysis_results"]["parax_data"].fod.efl


# No F-number is given; F/4 only sets the pupil.
out = {"f": focal_length(build(ROWS, 3.48 / 4))}
for number in range(1, 7):
    first = 2 * number - 1  # position in ROWS
    out[f"f_element{number}"] = focal_length(build(ROWS[first : first + 2], 0.1))
print(json.dumps(out))
