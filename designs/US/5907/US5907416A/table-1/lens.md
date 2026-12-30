# Head-up display for a flight simulator, 33 degrees wide, focused at 1 m

- lens: US5907416A/table-1
- source: US5907416A
- example: Table 1
- type: viewing system, mirrors
- elements: 8
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 16.65
- wavelength_um: 0.525
- reading: AI

## Description

A head-up display for a flight simulator. It shows numbers and signs of a small tube in front of the
pilot, on top of the projected landscape that is only 40 inches away. A hollow glass shell with a
hologram works as a mirror for the green light of the tube alone and lets the rest through. Its
center lies on the axis, so the pilot looks straight at it through a half mirror. Six lenses throw a
picture of the tube in front of the shell. By Hughes and Raytheon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -1016 from surface 1. It is a virtual picture in front of the eye: the
  distance is negative because it lies on the side of the shell.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 76 mm
  for drawings.
- Half field: 16.65 degrees.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 654.8628 | air | eye, stop |
| 2 | sphere | -454.9648 | 4.7752 | 1.5230/58.6 | combiner, inner face |
| 3 | sphere | -459.74 | -4.7752 | mirror | combiner, hologram on its outer face |
| 4 | sphere | -454.9648 | -117.1194 | air | combiner, inner face |
| 5 | sphere | infinity | -175.1076 | air | beam splitter, reflects here, unfolded |
| 6 | sphere | infinity | -62.484 | air | flat folding mirror, unfolded |
| 7 | sphere | infinity | -3.048 | 1.51680/64.17 | filter |
| 8 | sphere | infinity | -25.4 | air |  |
| 9 | sphere | 43.6372 | -17.8816 | 1.51680/64.17 | element 1, BK7 |
| 10 | sphere | 52.2478 | -1.2192 | air |  |
| 11 | sphere | -295.6814 | -22.8854 | 1.71300/53.83 | element 2, LAK8 |
| 12 | sphere | 151.7142 | -9.2202 | air |  |
| 13 | sphere | 91.186 | -12.7 | 1.72825/28.41 | element 3, SF10 |
| 14 | sphere | 131.191 | -16.4338 | air |  |
| 15 | sphere | -106.3498 | -30.48 | 1.51680/64.17 | element 4, BK7 |
| 16 | sphere | 691.8706 | -46.6598 | air |  |
| 17 | sphere | -70.7136 | -28.3972 | 1.51680/64.17 | element 5, BK7 |
| 18 | sphere | -676.8338 | -9.779 | air |  |
| 19 | sphere | 99.1108 | -7.62 | 1.62004/36.37 | element 6, F1 |
| 20 | sphere | -4484.624 | -16.2306 | air |  |
| 21 | sphere | infinity | -5.2578 | 1.51680/64.17 | face of the tube, cover glass |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| combiner_f | focal length of the combiner | surface 3 alone, half its radius | 228.6 | mm | 2.5 | printed | text: nine inches |
| half_field | half the horizontal field | edge of the 3 inch wide tube | 16.65 | deg | 2.5 | printed | text: 33.3 degrees |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints inches. All lengths are changed to mm here.
- The path is traced from the eye to the tube, as in the table of the patent. The beam splitter and
  the folding mirror are flat and stand as planes in a straight path. The patent turns them by 37.5
  and 56.25 degrees.
- The table gives glass numbers like 517642 and names. Catalog values at the d line are taken; the
  shell (B270) has 1.523. The filter and the face of the tube are only called flat or glass; BK7 is
  taken.
- With the virtual picture 40 inches in front of the eye the traced light meets 1.7 mm from the
  phosphor of the tube. For a picture at infinity it would be 35 mm.
- The hologram has the shape of the shell and works like a mirror of that shape. That fits the
  printed focal length of nine inches, half of 18.1 inches.
- The table was read by an AI from the text of the patent and traced before it was taken.
