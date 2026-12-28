"""US6853494B2/table: stereo microscope zoom system, 8 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d3, d6, d9
    1: (1.0, 31.65, 14.7, 2.65),
    2: (1.0, 23.18, 2.64, 23.18),
    3: (1.0, 2.0, 15.35, 31.65),
}


def rows(d3, d6, d9):
    """Radius (0 is flat), thickness, index."""
    return [
        (29.48, 2.0, 1.72342),  # 1
        (18.62, 3.5, 1.497),
        (-176.25, d3, None),
        (-123.57, 2.0, 1.57956),
        (12.93, 3.0, 1.76182),  # 5
        (19.69, d6, None),
        (-19.69, 3.0, 1.76182),
        (-12.93, 2.0, 1.57956),
        (123.57, d9, None),
        (176.25, 3.5, 1.497),  # 10
        (-18.62, 2.0, 1.72342),
        (-29.48, 10.0, None),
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
    return opm["analysis_results"]["parax_data"]


def beam_ratio(lens):
    """Height of the entering marginal ray divided by that at the last surface."""
    ray = lens.ax_ray
    return abs(float(ray[1][0]) / float(ray[-2][0]))


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    if position in (2,):  # printed only there
        out[f"m_{position}"] = beam_ratio(lens)
print(json.dumps(out))
