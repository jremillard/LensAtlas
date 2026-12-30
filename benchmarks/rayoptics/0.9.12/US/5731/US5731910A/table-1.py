"""US5731910A/table-1: camera zoom adapter, 4 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, object distance, d6, S2
    1: (0.935, 54.326, 54.717, 44.957),
    2: (0.935, 24.792, 60.949, 68.219),
    3: (0.935, 18.698, 52.126, 83.136),
    4: (0.935, 19.428, 41.766, 92.766),
    5: (0.935, 21.257, 32.256, 100.447),
    6: (0.935, 23.149, 23.676, 107.135),
    7: (0.935, 24.894, 15.875, 113.191),
    8: (0.935, 26.459, 8.708, 118.793),
    9: (0.935, 27.856, 2.06, 124.044),
}


def rows(d6, S2):
    """Radius (0 is flat), thickness, index at the e line."""
    return [
        (207.09, 5.1, 1.60994),  # 1
        (-16.555, 2.9, 1.67764),
        (-41.726, d6, None),
        (41.129, 4.97, 1.60994),
        (-16.555, 3.03, 1.67764),  # 5
        (-53.884, S2, None),
    ]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (epd, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd, distance)
    out[f"image_{position}"] = float(lens.img_dist)
print(json.dumps(out))
