"""US11751754B2/example-4: 11-element endoscope zoom at two positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, object distance, d8, d12
    1: (0.98, 4.433, 17.3, 1.57194, 0.2103),
    2: (1.17, 5.034, 1.75, 0.2573, 1.52494),
}


def rows(d8, d12):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 21."""
    return [
        (0.0, 0.31, (1.883, 40.76)),
        (1.185, 1.4966, None),
        (-2.5987, 0.2782, (1.883, 40.76)),
        (1.8543, 0.8726, (1.80518, 25.42)),
        (-3.1589, 0.4373, None),
        (-4.4343, 0.5238, (1.51633, 64.14)),
        (-2.0077, 0.2805, (1.883, 40.76)),
        (-2.1264, d8, None),
        (0.0, 0.0, None),  # 9, stop
        (2.2209, 0.4113, (1.48749, 70.23)),
        (-2.6888, 0.2805, (1.74077, 27.79)),
        (-16.1353, d12, None),
        (-9.7228, 0.2805, (1.48749, 70.23)),
        (1.9879, 0.1414, None),
        (2.9777, 0.7659, (1.51742, 52.43)),
        (-1.6381, 0.2805, (1.95906, 17.47)),
        (-2.4236, 0.0542, None),
        (0.0, 0.2828, (1.744, 44.78)),
        (-8.2626, 0.6812, None),
        (0.0, 5.2147, (1.63854, 55.38)),
        (0.0, 0.0, None),
    ]


def build(table, epd, distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 9:
            sm.set_stop()
    opm.update_model()
    return opm


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, distance)
    out[f"f_{position}"] = lens["analysis_results"]["parax_data"].fod.efl
print(json.dumps(out))
