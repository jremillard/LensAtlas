"""Color-corrected copying lens (apochromat), 6 elements, 100 mm, f/9, magnification 2, f/9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 135.719  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (28.47, 6.3, 1.717),  # 1
    (-51.778, 0.22, None),
    (-47.878, 1.3, 1.65412),
    (23.412, 0.31, None),
    (37.264, 1.45, 1.744),  # 5
    (53.532, 10.0, None),
    (-29.112, 2.18, 1.744),
    (-19.422, 0.33, None),
    (-16.768, 2.0, 1.65412),
    (284.461, 0.24, None),  # 10
    (288.497, 4.42, 1.717),
    (-25.773, 286.8854, None),  # 12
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
