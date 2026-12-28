"""US10898061B2/example-1: eight-element endoscope zoom at two positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr.wideangle import find_real_enp

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, object distance, d6, d14, d19
    1: (1.29, 9, 70.7, 13.08, 1.658, 0.765, 0.00004),
    2: (1.77, 11.2, 40.6, 2.43, 0.218, 2.205, 0.000072),
}


def rows(d6, d14, d19):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 19."""
    return [
        (0.0, 0.46, (1.883, 40.8)),
        (1.812, 0.801, None),
        (-1.681, 0.805, (1.80611, 40.7)),
        (-2.106, 0.058, None),
        (1.85, 0.378, (1.7495, 35.3)),
        (2.299, d6, None),
        (0.0, 0.092, None),  # stop
        (2.231, 0.345, (1.804, 46.6)),
        (6.668, 0.058, None),
        (1.84, 0.396, (1.883, 40.8)),
        (1.365, 0.416, None),
        (-10.619, 0.345, (1.84666, 23.8)),
        (2.083, 0.671, (1.72916, 54.7)),
        (-1.834, d14, None),
        (5.034, 0.46, (1.72916, 54.7)),
        (16.258, 0.779, None),
        (0.0, 1.0, (1.51407, 73.4)),
        (0.0, 0.25, (1.51, 63)),
        (0.0, d19, None),
    ]


def build(table, epd, angle, distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 7:
            sm.set_stop()
    opm.update_model()
    return opm


out = {}
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle, distance)
    out[f"f_{position}"] = lens["analysis_results"]["parax_data"].fod.efl
    # find_real_enp traces the chief ray that leaves the object at the half field angle.
    # trace_base would start at a point of the near object that belongs to the paraxial entrance
    # pupil: another angle.
    fld = lens["optical_spec"]["fov"].fields[1]
    _, result = find_real_enp(lens, lens["seq_model"].stop_surface, fld, D_NM)
    ray = result.pkg.ray
    out[f"ih_{position}"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
