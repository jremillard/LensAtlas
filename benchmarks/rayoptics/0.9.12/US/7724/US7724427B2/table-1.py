"""US7724427B2/table-1: stereo microscope zoom system, 9 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), a1, a2, a3, a4
    1: (23.0, 68.657, 11.189, 28.039, 0.016),
    2: (23.0, 39.472, 40.373, 12.818, 15.237),
    3: (23.0, 2.098, 77.747, 3.104, 24.951),
}


def rows(a1, a2, a3, a4):
    """Radius (0 is flat), thickness, index."""
    return [
        (55.83, 4.5, 1.53019),  # 1
        (-55.83, 2.3, 1.58482),
        (0.0, a1, None),
        (-35.2275, 1.4, 1.74791),
        (9.173, 2.5, 1.812659),  # 5
        (25.1205, a2, None),
        (30.0675, 1.5, 1.812659),
        (15.07, 1.8, 1.48914),
        (18.969, 2.9, 1.71616),
        (-44.9896, 1.0, None),  # 10
        (0.0, a3, None),
        (-47.6566, 1.3, 1.62068),
        (7.944, 2.9, 1.62408),
        (41.8692, a4, None),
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
    out[f"m_{position}"] = beam_ratio(lens)
print(json.dumps(out))
