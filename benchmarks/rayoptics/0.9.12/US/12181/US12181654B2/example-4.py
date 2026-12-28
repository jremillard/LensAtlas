"""US12181654B2/example-4: five-element endoscope lens at two object distances. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

E_NM = 546.074
STOP = 7
POSITIONS = {  # focal length, F-number, half field, object distance, d4, d6
    1: (0.557, 3.53, 63.55, 12.0, 0.842, 0.4636),
    2: (0.543, 3.52, 65.65, 4.67, 0.952, 0.3535),
}


def rows(d4, d6):
    """Surface: radius (0 is flat), thickness, index at the e line."""
    return [
        (0.0, 0.17, 1.88815),
        (0.6692, 0.4, None),
        (0.0, 0.33, 1.49557),
        (0.0, d4, None),
        (-0.9478, 0.4, 1.51825),
        (-0.9478, d6, None),
        (0.0, 0.02, None),
        (1.6435, 0.88, 1.58482),
        (-31.7941, 0.285, None),
        (1.2698, 0.935, 1.48915),
        (-0.8328, 0.223, 1.93429),
        (-2.1041, 0.61, None),
        (0.0, 0.65, 1.51825),
        (0.0, 0.38, 1.507),
    ]


def build(table, epd, angle, distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(E_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
out = {}
for name, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle, distance)
    out[f"f_{name}"] = lens["analysis_results"]["parax_data"].fod.efl / 1.507
    if name == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, E_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, E_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
