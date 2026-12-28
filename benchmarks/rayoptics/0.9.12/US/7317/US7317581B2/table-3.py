"""US7317581B2/table-3: ten-element fisheye zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618
POSITIONS = {  # focal length, F-number, half field, d9, d19
    1: (9.99, 3.6, 89.0, 14.16, 38.970626),
    2: (12.0, 4.0, 70.9, 8.98, 43.587471),
    3: (16.1, 4.7, 51.2, 2.42, 53.009168),
}


def rows(d9, d19):
    """Surface: radius, thickness, (index, Abbe number)."""
    return [
        (78.49, 1.9, (1.72916, 54.7)),
        (20.131, 11.31, None),
        (75.438, 1.5, (1.7725, 49.6)),
        (16.614, 9.11, None),
        (-221.111, 1.5, (1.883, 40.8)),
        (21.73, 0.7, None),
        (20.049, 8.5, (1.71736, 29.5)),
        (-15.35, 1.5, (1.883, 40.8)),
        (-80.922, d9, None),
        (0.0, 1.2, None),  # 10: stop
        (38.56, 2.5, (1.66998, 39.3)),
        (-408.76, 0.8, None),
        (44.7, 13.03, (1.497, 81.6)),
        (-11.306, 2.87, (1.883, 40.8)),
        (-26.608, 1.3, None),
        (-134.343, 1.5, (1.80518, 25.4)),
        (33.503, 0.31, None),
        (57.904, 3.05, (1.6968, 55.5)),
        (-20.5, d19, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 10:
            sm.set_stop()
    opm.update_model()
    return opm


out = {}
for name, (focal, f_number, angle, *spaces) in POSITIONS.items():
    fod = build(rows(*spaces), focal / f_number, angle)["analysis_results"]["parax_data"].fod
    out[f"f_{name}"] = fod.efl
    out[f"bf_{name}"] = fod.bfl
print(json.dumps(out))
