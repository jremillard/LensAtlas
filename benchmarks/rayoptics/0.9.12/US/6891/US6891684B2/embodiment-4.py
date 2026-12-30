"""Macro lens, f/2.8, 12 elements, to life size, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d12, d13, d18, d22
    1: (1e10, 1.38246, 12.98057, 17.15679, 0.93291, 44.82858),
    2: (108.352, 4.371874, 9.991211, 8.413058, 9.142834, 45.3624),
    3: (51.87, 9.029904, 5.333271, 0.858992, 17.26707, 44.79237),
}


def rows(d7, d12, d13, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (110.9556, 1.99187, 1.612716),  # 1
        (23.39728, 8.75644, None),
        (101.97027, 4.0, 1.804398),
        (-72.34949, 0.68904, None),
        (33.83231, 5.1559, 1.651597),  # 5
        (-46.82644, 1.8495, 1.84666),
        (-9245.25134, d7, None),
        (-179.79613, 1.36572, 1.882997),
        (32.27252, 4.1531, None),
        (-32.62375, 2.0, 1.639999),  # 10
        (34.19271, 7.06762, 1.834807),
        (-29.04183, d12, None),
        (0.0, d13, None),
        (306.99026, 3.52797, 1.603112),
        (-45.2244, 0.45673, None),  # 15
        (41.7108, 5.18931, 1.563839),
        (-41.78514, 1.17942, 1.84666),
        (1196.39387, d18, None),
        (235.02405, 1.1846, 1.772499),
        (24.53977, 1.23699, None),  # 20
        (25.46594, 3.37421, 1.761821),
        (38.5115, d22, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
