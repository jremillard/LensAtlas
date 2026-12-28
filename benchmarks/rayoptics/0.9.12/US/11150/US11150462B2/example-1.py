"""US11150462B2/example-1: endoscope objective at two focus positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr.wideangle import find_real_enp

E_NM = 546.074

POSITIONS = {  # focal length, F-number, half field, object distance, d10, d12, d17
    1: (1.044, 2.99, 68.4, 26.5, 0.28, 1.131, -0.000253),
    2: (1.063, 3.07, 64.0, 8.95, 0.855, 0.556, -0.000236),
}


def rows(d10, d12, d17):
    """Radius (0 is flat), thickness, index at the e line (None is air)."""
    return [
        (0.0, 0.38, 1.88815),
        (1.415, 0.869, None),
        (0.0, 0.62, 1.523),
        (0.0, 0.38, None),
        (-3.397, 0.484, 1.51825),
        (0.0, 2.893, 1.88815),
        (-4.011, 0.05, None),
        (3.732, 0.795, 1.48915),
        (0.0, 0.25, None),
        (0.0, d10, None),
        (3.31, 0.468, 1.80642),
        (2.418, d12, None),
        (4.145, 1.622, 1.77621),
        (-1.677, 0.5, 1.93429),
        (-4.343, 0.842, None),
        (0.0, 2.0, 1.51825),
        (0.0, d17, None),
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
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness] if index is None else [radius, thickness, index])
        if i == 10:
            sm.set_stop()
    opm.update_model()
    return opm


out = {}
for position, (f, f_number, angle, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), f / f_number, angle, distance)
    out[f"f_{position}"] = lens["analysis_results"]["parax_data"].fod.efl
    if position == 1:
        # find_real_enp traces the chief ray that leaves the object at the half field angle.
        # trace_base would start at a point of the near object that belongs to the paraxial entrance
        # pupil: another angle.
        fld = lens["optical_spec"]["fov"].fields[1]
        _, result = find_real_enp(lens, lens["seq_model"].stop_surface, fld, E_NM)
        ray = result.pkg.ray
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
