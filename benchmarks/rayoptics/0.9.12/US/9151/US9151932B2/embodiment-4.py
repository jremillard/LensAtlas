"""Mirror telephoto lens, 292.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d16, d18, d20
    1: (1e10, 0.945, 18.438041, 49.944011, 1.023017),
    2: (2831.156394, 14.011863, 5.371177, 49.944011, 1.011356),
}


def rows(d13, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (236.336, 6.75, 1.5168),  # 1
        (0.0, 51.0, None),
        (-146.726, 6.0, 1.5168),
        (-214.196, -6.0, "mirror"),
        (-146.726, -48.75, None),  # 5
        (-54.304, -3.75, 1.497),
        (-290.668, -0.525, None),
        (839.663, -3.0, 1.7725),
        (-158.25, 3.0, "mirror"),
        (839.663, 0.525, None),  # 10
        (-290.668, 3.75, 1.497),
        (-54.304, 19.875, None),
        (0.0, d13, None),
        (-533.073, 3.0, 1.834),
        (-44.008, 1.13, 1.618),  # 15
        (27.188, d16, None),
        (34.011, 3.0, 1.48749),
        (116.817, d18, None),
        (0.0, 2.0, 1.5168),
        (0.0, d20, None),  # 20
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
# The patent leaves out the minus sign.
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
